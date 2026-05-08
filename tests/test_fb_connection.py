import os
import sys

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.database import SessionLocal
from domain.models import Integration, PlatformEnum
from services.facebook_service import FacebookService

def test_connection():
    print("📡 Testing Facebook API Connection...")
    
    db = SessionLocal()
    try:
        # 1. Fetch Credentials from DB
        tenant_id = os.getenv("TENANT_ID", "demo_client")
        integration = db.query(Integration).filter(
            Integration.tenant_id == tenant_id,
            Integration.platform == PlatformEnum.FB
        ).first()
        
        if not integration:
            print("❌ No Integration found in Database. Run bootstrap_integration.py first.")
            return

        print(f"🔑 Using Token from DB: {integration.access_token[:10]}...")
        
        print("   Initializing FacebookService...")
        try:
            # 2. Initialize Service
            fb_service = FacebookService(
                access_token=integration.access_token,
                ad_account_id=integration.ad_account_id
            )
            print("   ✅ Service Initialized.")
        except Exception as e:
            print(f"   ❌ Service Init Failed: {e}")
            raise e
        
        # 3. Validate Token
        print("   Validating Token...")
        is_valid = fb_service.validate_token()
        
        if is_valid:
            print("✅ Token is VALID!")
            
            # 4. Try fetching Insights (Campagin Level)
            print("📊 Fetching Last 1 Day Insights...")
            insights = fb_service.fetch_daily_insights(days=1)
            
            if insights:
                print(f"✅ Successfully fetched {len(insights)} campaigns.")
                print("   Sample Data:", insights[0]['campaign_name'], f"Spend: {insights[0]['spend']}")
            else:
                print("⚠️  Token valid, but no insights returned (Project might be paused or empty range).")
                
        else:
            print("❌ Token Validation FAILED.")
            
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    test_connection()
