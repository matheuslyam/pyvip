import os
import sys

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.database import SessionLocal
from domain.models import MarketingMetric

def reset_metrics():
    print("🧹 Starting Data Cleanup (Reset Metrics)...")
    
    tenant_id = os.getenv("TENANT_ID", "demo_client")
    
    db = SessionLocal()
    try:
        # Count before
        count = db.query(MarketingMetric).filter(MarketingMetric.tenant_id == tenant_id).count()
        print(f"📊 Found {count} records to delete.")
        
        if count == 0:
            print("✅ Table is already empty.")
            return

        # Delete all metrics for this tenant
        # This removes CSV imports, Sheet data, and previous API syncs
        db.query(MarketingMetric).filter(MarketingMetric.tenant_id == tenant_id).delete()
        
        db.commit()
        print(f"✅ Successfully deleted {count} records.")
        print("board is Clean! 🧼")
        
    except Exception as e:
        print(f"❌ Error during reset: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    reset_metrics()
