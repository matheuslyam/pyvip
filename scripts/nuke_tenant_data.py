import sys
import os

# Go up to the root directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.database import SessionLocal
from domain.models import MarketingMetric

def nuke_data():
    db = SessionLocal()
    print(f"🔌 Connected to: {db.get_bind().url}")
    
    # DEBUG: List all tenants in DB
    tenants = db.query(MarketingMetric.tenant_id).distinct().all()
    print(f"📊 Available Tenants in DB: {[t[0] for t in tenants]}")

    tenant_id = os.getenv("TENANT_ID", "demo_client")
    
    print(f"💣 NUKING DATA FOR TENANT: {tenant_id}")
    
    try:
        # Delete Metrics
        deleted_metrics = db.query(MarketingMetric).filter(MarketingMetric.tenant_id == tenant_id).delete()
        print(f"✅ Deleted {deleted_metrics} rows from MarketingMetric")
        
        # Delete Integrations (Optional? User said 'zerado' dashboard)
        # If we keep integration, future syncs might work. If we delete, user starts fresh.
        # Let's keep Integration for now to allow re-sync, or delete if user wants FULL reset.
        # User said: "remove mock data", "nao quero dados nenhum".
        # Let's stick to Metrics for now as that's what shows up in dashboard.
        
        db.commit()
        print("🚀 Nuke Complete. Database is clean.")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    nuke_data()
