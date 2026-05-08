import os
import sys

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.database import SessionLocal
from domain.models import PlatformEnum
from services.analytics_service import AnalyticsService

def trigger_sync():
    print("🚀 Triggering Manual Facebook Sync...")
    
    db = SessionLocal()
    try:
        service = AnalyticsService(db)
        
        # Get Integration
        tenant_id = os.getenv("TENANT_ID", "demo_client")
        integration = service.get_integration(tenant_id, PlatformEnum.FB)
        
        if not integration:
            print("❌ No Integration found. Run bootstrap_integration.py first.")
            return

        print(f"📡 Syncing for Account: {integration.ad_account_id}...")
        
        # Run Sync
        success, msg = service.sync_facebook_data(integration)
        
        if success:
            print(f"✅ {msg}")
        else:
            print(f"❌ Sync Failed: {msg}")
            
    except Exception as e:
        print(f"❌ Critical Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    trigger_sync()
