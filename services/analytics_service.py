from sqlalchemy.orm import Session
from domain.models import Integration, MarketingMetric, PlatformEnum
from services.facebook_service import FacebookService
from services.google_sheets_service import GoogleSheetsService
from modules.security_utils import decrypt_value
from datetime import datetime, date
import pandas as pd
import logging

class AnalyticsService:
    def __init__(self, db: Session):
        self.db = db
        logging.info("AnalyticsService Initialized (Source Logic v2)")

    def get_last_sync_info(self, tenant_id: str):
        """
        Retrieves the most recent 'last_sync' date across all integrations for a tenant.
        """
        integration = self.db.query(Integration).filter(
            Integration.tenant_id == tenant_id
        ).order_by(Integration.last_sync.desc()).first()
        
        if integration and integration.last_sync:
            return integration.last_sync
        return None

    def get_integration(self, tenant_id: str, platform=PlatformEnum.FB):
        return self.db.query(Integration).filter(
            Integration.tenant_id == tenant_id,
            Integration.platform == platform
        ).first()

    def create_or_update_integration(self, tenant_id, ad_account_id, encrypted_token, platform=PlatformEnum.FB):
        integration = self.get_integration(tenant_id, platform)
        if not integration:
            integration = Integration(
                tenant_id=tenant_id,
                platform=platform,
                ad_account_id=ad_account_id,
                access_token=encrypted_token
            )
            self.db.add(integration)
        else:
            # NOVO: Limpar dados se a conta de anúncio mudar
            if integration.ad_account_id != ad_account_id:
                logging.info(f"Ad Account ID changed from {integration.ad_account_id} to {ad_account_id} for tenant {tenant_id} on {platform}. Wiping old metrics...")
                self.db.query(MarketingMetric).filter(
                    MarketingMetric.tenant_id == tenant_id,
                    MarketingMetric.platform == platform
                ).delete(synchronize_session=False)

            integration.ad_account_id = ad_account_id
            integration.access_token = encrypted_token
        
        self.db.commit()
        return integration

    def sync_google_sheets(self, integration: Integration):
        """
        Fetches data from Google Sheet URL (stored in access_token/ad_account_id)
        and saves to MarketingMetric table (Platform=GSHEETS).
        """
        if not integration or not integration.access_token: # access_token holds the URL
             return False, "No Sheet URL found."
             
        # Decrypt URL (we stored it encrypted for consistency, though it's public)
        try:
            # Wait, did I encrypt the URL? Ideally yes for consistency with create_or_update logic in app.py
            sheet_url = decrypt_value(integration.access_token)
        except Exception:
             return False, "Failed to decrypt URL."

        try:
            gs_service = GoogleSheetsService()
            data = gs_service.fetch_from_public_url(sheet_url)
            
            if not data:
                return False, "Sheet returned no valid data (Check column names: Date, Spend, Impressions)."

            count = 0
            for record in data:
                try:
                    record_date = datetime.strptime(record['date'], '%Y-%m-%d').date()
                except Exception:
                    continue # Skip invalid date parsing result

                camp_name = record.get('campaign_name', 'Sheet Campaign')
                
                # Check for existing record
                metric = self.db.query(MarketingMetric).filter(
                    MarketingMetric.tenant_id == integration.tenant_id,
                    MarketingMetric.platform == PlatformEnum.GSHEETS,
                    MarketingMetric.date == record_date,
                    MarketingMetric.campaign_name == camp_name
                ).first()

                if not metric:
                    metric = MarketingMetric(
                        tenant_id=integration.tenant_id,
                        platform=PlatformEnum.GSHEETS,
                        date=record_date,
                        campaign_name=camp_name
                    )
                    self.db.add(metric)
                    count += 1
                
                # Update values
                metric.spend = float(record.get('spend', 0))
                metric.impressions = int(record.get('impressions', 0))
                metric.clicks = int(record.get('clicks', 0))
                metric.link_clicks = int(record.get('link_clicks', 0))
                metric.updated_at = datetime.utcnow()

            integration.last_sync = datetime.utcnow()
            self.db.commit()
            return True, f"Sync successful. Imported {len(data)} rows."
            
        except Exception as e:
            self.db.rollback()
            logging.error(f"Sheet Sync failed: {e}")
            return False, str(e)


    def sync_facebook_data(self, integration: Integration):
        """
        Fetches data from FB API.
        """
        if not integration or not integration.access_token:
            return False, "No credentials found."

        try:
            token = decrypt_value(integration.access_token)
            fb_service = FacebookService(token, integration.ad_account_id)
            data = fb_service.fetch_daily_insights(days=30, level='ad')
            
            if not data:
                return False, "No data returned from Facebook API." 

            # Clear existing data for the sync period to prevent mixing Campaign-Level and Ad-Level data
            # We determine the date range from the fetched data
            if data:
                dates = {datetime.strptime(r['date'], '%Y-%m-%d').date() for r in data}
                min_date = min(dates)
                max_date = max(dates)
                
                self.db.query(MarketingMetric).filter(
                    MarketingMetric.tenant_id == integration.tenant_id,
                    MarketingMetric.platform == integration.platform,
                    MarketingMetric.date >= min_date,
                    MarketingMetric.date <= max_date
                ).delete(synchronize_session=False)
                self.db.commit()

            for record in data:
                record_date = datetime.strptime(record['date'], '%Y-%m-%d').date()
                camp_id = record.get('campaign_id')
                ad_id = record.get('ad_id')
                
                # Since we cleared data, we can just Insert
                metric = MarketingMetric(
                    tenant_id=integration.tenant_id,
                    platform=integration.platform,
                    date=record_date,
                    campaign_id=camp_id,
                    ad_id=ad_id,
                    campaign_name=record.get('campaign_name'),
                    adset_name=record.get('adset_name'),                   # New
                    ad_name=record.get('ad_name'),
                    creative_name=record.get('ad_name'), # We use Ad Name as Creative Name for now
                    spend=record['spend'],
                    impressions=record['impressions'],
                    clicks=record['clicks'],
                    link_clicks=record['link_clicks'],
                    conversions=record.get('conversions', 0),
                    # New Metadata
                    reach=record.get('reach', 0),
                    frequency=record.get('frequency', 0.0),
                    unique_clicks=record.get('unique_link_clicks', 0),
                    unique_ctr=record.get('unique_ctr', 0.0),
                    revenue=record.get('revenue', 0.0)
                )
                
                # Calculate CPR (Avoid division by zero)
                if metric.conversions > 0:
                    metric.cpr = metric.spend / metric.conversions
                else:
                    metric.cpr = 0.0
                    
                metric.updated_at = datetime.utcnow()
                self.db.add(metric)

            integration.last_sync = datetime.utcnow()
            self.db.commit()
            return True, f"Sync successful. Processed {len(data)} records."
            
        except Exception as e:
            self.db.rollback()
            logging.error(f"Sync failed: {e}")
            return False, str(e)

    def get_performance_data(self, tenant_id: str, start_date: date, end_date: date):
        """
        Priority Strategy:
        1. GSHEETS (If active and synced recently?) 
           -> Actually, Dashboard should prioritize Sheet data as per request "while FB not configured".
           -> Let's check: If FB Integration exists -> Use FB? 
           -> Request: "Prioritize Sheet data WHILE FB API is not configured."
           -> So: If FB Integration Active -> FB. Else If Sheet Integration Active -> Sheet. Else -> Mock.
        """
        
        # 1. PRIORITY: Database Data (Manual Import or Synced)
        # We query the DB first. If valid data exists for this tenant/period, we return it.
        # This solves the issue where "CSV Import" doesn't create an Integration record but has data.
        df_db = self._query_db(tenant_id, None, start_date, end_date) # Platform=None means query all
        if not df_db.empty:
            df_db['Source'] = 'Database' # Flag for UI
            return df_db

        # 2. NO MOCK DATA (User Request: "Quero ele zerado")
        # If no data in DB, return empty DataFrame with expected columns to prevent UI crashes
        # We need to return an empty DF with the correct schema
        columns = [
            'Date', 'Campaign_Name', 'AdSet_Name', 'Ad_Name', 'Creative_Name',
            'Creative_Image', 'Spend', 'Impressions', 'Clicks', 'Link_Clicks',
            'Revenue', 'Conversions', 'CPR', 'Conversion_Type',
            'CPC', 'CTR', 'ROAS', 'Source',
            'Reach', 'Frequency', 'Unique_Clicks', 'Unique_CTR'
        ]
        return pd.DataFrame(columns=columns)

    def _query_db(self, tenant_id, platform, start_date, end_date):
        query = self.db.query(MarketingMetric).filter(
            MarketingMetric.tenant_id == tenant_id,
            MarketingMetric.date >= start_date,
            MarketingMetric.date <= end_date
        )
        
        # If platform is specified, filter by it. If None, get all.
        if platform:
            query = query.filter(MarketingMetric.platform == platform)
            
        metrics = query.all()
        
        if not metrics:
            return pd.DataFrame()

        data = []
        for m in metrics:
            data.append({
                'Date': pd.to_datetime(m.date),
                'Campaign_Name': m.campaign_name or 'Unknown',
                'AdSet_Name': m.adset_name or 'All AdSets',
                'Ad_Name': m.ad_name or 'All Ads',
                'Creative_Name': m.creative_name or 'Standard Creative',
                'Creative_Image': None,
                'Spend': m.spend,
                'Impressions': m.impressions,
                'Clicks': m.clicks,
                'Link_Clicks': m.link_clicks,
                'Revenue': m.revenue,
                'Conversions': m.conversions,
                'CPR': m.cpr,
                'Conversion_Type': m.conversion_type,
                'Reach': m.reach,
                'Frequency': m.frequency,
                'Unique_Clicks': m.unique_clicks,
                'Unique_CTR': m.unique_ctr
            })
        
        df = pd.DataFrame(data)
        
        if not df.empty:
            # CPC = Spend / Link_Clicks (User Request)
            df['CPC'] = df.apply(lambda x: x['Spend'] / x['Link_Clicks'] if x['Link_Clicks'] > 0 else 0, axis=1)
            
            # CTR = Unique CTR (from API)
            df['CTR'] = df['Unique_CTR']
            
            # If CPR is 0 but we have conversions and spend, calculate it
            df['CPR'] = df.apply(lambda x: x['Spend'] / x['Conversions'] if x['Conversions'] > 0 and x['CPR'] == 0 else x['CPR'], axis=1)
            df['ROAS'] = 0.0
        
        return df
