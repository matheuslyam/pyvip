from facebook_business.api import FacebookAdsApi
from facebook_business.adobjects.adaccount import AdAccount
from datetime import datetime, timedelta
import logging

class FacebookService:
    def __init__(self, access_token, ad_account_id):
        self.access_token = access_token
        # Normalize ad_account_id: remove 'act_' if present to avoid double prefixing
        self.ad_account_id = str(ad_account_id).replace('act_', '')
        # Initialize API
        try:
            FacebookAdsApi.init(access_token=self.access_token)
        except Exception as e:
            logging.error(f"Failed to initialize Facebook API: {e}")
            raise e

    def _parse_total_conversions(self, actions):
        """
        Aggregates critical conversion events from the actions list.
        Prioritizes 'lead', 'purchase', and message initiations to avoid double-counting.
        """
        if not actions:
            return 0
            
        # Events to count as "Results"
        # We use the generic 'lead' and 'purchase' which usually aggregate the specific subtypes
        target_events = {
            'onsite_conversion.messaging_conversation_started_7d'
        }
        
        total = 0
        for item in actions:
            if item.get('action_type') in target_events:
                total += float(item.get('value', 0))
                
        return int(total)

    def fetch_daily_insights(self, days=30, level='campaign'):
        """
        Fetches daily insights for the ad account at specified level (campaign or ad).
        Returns a list of dictionaries.
        """
        if not self.ad_account_id or not self.access_token:
            return []

        # Ensure ad_account_id has 'act_' prefix
        account_id = self.ad_account_id
        if not account_id.startswith('act_'):
            account_id = f'act_{account_id}'

        account = AdAccount(account_id)
        
        fields = [
            'date_start',
            'campaign_id',
            'campaign_name',
            'spend',
            'impressions',
            'clicks',                  # All Clicks (Available but we will prioritize unique link clicks)
            'inline_link_clicks',      # Link Clicks
            'actions',                 # Conversions
            'action_values',           # Revenue
            'cpc',
            'ctr',
            'cpm',
            'reach',                   # New: User Requested
            'frequency',               # New: User Requested
            'unique_inline_link_clicks',      # New: Unique Link Clicks
            'unique_inline_link_click_ctr',   # New: Unique CTR
            'ad_id',                          # New: Ad Level
            'ad_name',                        # New: Ad Level
            'adset_id',                       # New: AdSet Level
            'adset_name',                     # New: AdSet Level
        ]
        
        params = {
            'time_range': {
                'since': (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d'),
                'until': datetime.now().strftime('%Y-%m-%d'),
            },
            'level': level,
            'time_increment': 1,
        }

        try:
            insights = account.get_insights(fields=fields, params=params)
            
            # Convert to list of dicts
            data = []
            for item in insights:
                data.append({
                    'date': item['date_start'],
                    'campaign_id': item.get('campaign_id'),
                    'campaign_name': item.get('campaign_name'),
                    'adset_id': item.get('adset_id'),                      # New
                    'adset_name': item.get('adset_name'),                  # New
                    'ad_id': item.get('ad_id'),                            # New
                    'ad_name': item.get('ad_name'),                        # New
                    'spend': float(item.get('spend', 0)),
                    'impressions': int(item.get('impressions', 0)),
                    'clicks': int(item.get('clicks', 0)),
                    'link_clicks': int(item.get('inline_link_clicks', 0)),
                    'conversions': self._parse_total_conversions(item.get('actions', [])),
                    'cpc': float(item.get('cpc', 0)) if item.get('cpc') else 0.0,
                    'ctr': float(item.get('ctr', 0)) if item.get('ctr') else 0.0,
                    'cpm': float(item.get('cpm', 0)) if item.get('cpm') else 0.0,
                    # New Fields
                    'reach': int(item.get('reach', 0)),
                    'frequency': float(item.get('frequency', 0)) if item.get('frequency') else 0.0,
                    'unique_link_clicks': int(item.get('unique_inline_link_clicks', 0)),
                    'unique_ctr': float(item.get('unique_inline_link_click_ctr', 0)) if item.get('unique_inline_link_click_ctr') else 0.0,
                })
            return data
            
        except Exception as e:
            logging.error(f"Error fetching Facebook Insights: {e}")
            print(f"Error details: {e}")
            return []

    def validate_token(self):
        """Checks if the token is valid."""
        try:
            me = AdAccount(f'act_{self.ad_account_id}')
            me.api_get(fields=['name'])
            return True
        except Exception:
            return False
