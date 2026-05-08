import os
import sys
from datetime import datetime, timedelta
from facebook_business.api import FacebookAdsApi
from facebook_business.adobjects.adaccount import AdAccount

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.database import SessionLocal
from domain.models import Integration, PlatformEnum
from modules.security_utils import decrypt_value

def diagnose_metrics():
    print("🕵️ Starting Facebook API Metric Diagnosis...")
    
    db = SessionLocal()
    try:
        # Get Credentials
        tenant_id = os.getenv("TENANT_ID", "demo_client")
        integration = db.query(Integration).filter(
            Integration.tenant_id == tenant_id,
            Integration.platform == PlatformEnum.FB
        ).first()
        
        if not integration:
            print("❌ No active Facebook integration found.")
            return

        token = decrypt_value(integration.access_token)
        account_id = integration.ad_account_id
        if not account_id.startswith('act_'):
            account_id = f"act_{account_id}"
            
        print(f"🆔 Account: {account_id}")
        
        # Initialize API
        FacebookAdsApi.init(access_token=token)
        account = AdAccount(account_id)
        
        # Define fields to inspect (Expanded list to find "missing" data)
        fields = [
            'date_start',
            'campaign_name',
            'spend',
            'impressions',
            'clicks',                  # All Clicks
            'inline_link_clicks',      # Link Clicks (Indices)
            'actions',                 # Conversions/Results
            'action_values',           # Revenue
            'cpc',                     # API calculated CPC
            'ctr',                     # API calculated CTR
            'cpp',                     # Cost per Pixel Purchase?
            'cpm'
        ]
        
        # Fetch data for LAST 3 DAYS (to ensure we have some data)
        params = {
            'time_range': {
                'since': (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d'),
                'until': datetime.now().strftime('%Y-%m-%d'),
            },
            'level': 'campaign',
            'time_increment': 1,
        }
        
        print("\n📡 Fetching Raw Insights (Last 3 Days)...")
        insights = account.get_insights(fields=fields, params=params)
        
        if not insights:
            print("⚠️ No data returned for the last 3 days.")
            return

        print(f"✅ Found {len(insights)} records. Analyzing the first one with data...\n")
        
        for item in insights:
            # Analyze all items to see what's happening
            # if float(item.get('spend', 0)) == 0:
            #     continue
                
            print(f"📅 Date: {item['date_start']} | Campaign: {item['campaign_name']}")
            print("-" * 50)
            print(f"💰 Spend:          {item.get('spend')}")
            print(f"👀 Impressions:    {item.get('impressions')}")
            print(f"🖱️ Clicks (All):   {item.get('clicks')} (Used for 'All Clicks' CTR?)")
            print(f"🔗 Link Clicks:    {item.get('inline_link_clicks')} (Used for 'Link Click' CTR?)")
            
            # Check Actions (Results)
            actions = item.get('actions', [])
            print(f"🎯 Actions (Raw):  {actions}")
            
            # Derived Metrics from API
            print(f"💡 API CTR:        {item.get('ctr')}")
            print(f"💡 API CPC:        {item.get('cpc')}")
            print(f"💡 API CPM:        {item.get('cpm')}")
            
            print("-" * 50)
            break # Analyze just one active day/campaign to avoid flood

    except Exception as e:
        print(f"❌ Diagnosis failed: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    diagnose_metrics()
