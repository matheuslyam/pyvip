import os
import sys
from dotenv import load_dotenv
from datetime import datetime

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.database import SessionLocal
from domain.models import Integration, PlatformEnum
from modules.security_utils import encrypt_value

def bootstrap_integration():
    print("🚀 Bootstrapping Facebook Integration...")
    
    # Load .env
    load_dotenv()
    
    token = os.getenv('FB_ACCESS_TOKEN')
    account_id = os.getenv('FB_AD_ACCOUNT_ID')
    
    if not token or not account_id:
        print("❌ Error: FB_ACCESS_TOKEN or FB_AD_ACCOUNT_ID not found in .env")
        return
        
    print(f"🔑 Token Found: {token[:10]}...")
    print(f"🆔 Account ID: {account_id}")

    # Encrypt Token
    encrypted_token = encrypt_value(token)
    
    db = SessionLocal()
    try:
        # Upsert Integration
        tenant_id = os.getenv('TENANT_ID', 'demo_client')
        integration = db.query(Integration).filter(
            Integration.tenant_id == tenant_id,
            Integration.platform == PlatformEnum.FB
        ).first()

        if not integration:
            print("✨ Creating New Integration Record...")
            integration = Integration(
                tenant_id=tenant_id,
                platform=PlatformEnum.FB,
                # name='Facebook Ads (System User)', # Removed: Not in model
                access_token=encrypted_token,
                ad_account_id=account_id,
                # status='active', # Removed: Not in model
                last_sync=datetime.utcnow()
            )
            db.add(integration)
        else:
            print("🔄 Updating Existing Integration Record...")
            integration.access_token = encrypted_token
            integration.ad_account_id = account_id
            # integration.status = 'active' # Removed
            # integration.updated_at = datetime.utcnow() # Removed: Not in model
            integration.last_sync = datetime.utcnow()
            
        db.commit()
        print("✅ Integration Saved to Database!")
        
    except Exception as e:
        print(f"❌ Database Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    bootstrap_integration()
