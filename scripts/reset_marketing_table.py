import sys
import os

# Go up to the root directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.database import engine, Base
from domain.models import MarketingMetric

def reset_table():
    print("🔄 Resetting MarketingMetric Table...")
    
    # 1. Drop Table
    try:
        MarketingMetric.__table__.drop(engine)
        print("✅ Dropped table 'marketing_metrics'")
    except Exception as e:
        print(f"⚠️ Could not drop table (maybe didn't exist): {e}")
        
    # 2. Recreate All Tables (Only creates missing ones)
    try:
        Base.metadata.create_all(bind=engine)
        print("✅ Recreated table 'marketing_metrics' with Validation Columns")
    except Exception as e:
        print(f"❌ Error recreating table: {e}")

if __name__ == "__main__":
    reset_table()
