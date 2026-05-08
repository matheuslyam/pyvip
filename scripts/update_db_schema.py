import sqlite3
import os

# Database path (relative to where script is run, usually project root)
DB_PATH = 'data/app.db'

def migrate():
    print(f"Migrating database at {DB_PATH}...")
    
    if not os.path.exists(DB_PATH):
        print(f"Database not found at {DB_PATH}. Skipping migration (will be created by app).")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        # Check if columns exist
        cursor.execute("PRAGMA table_info(marketing_metrics)")
        columns = [info[1] for info in cursor.fetchall()]
        
        new_columns = {
            'ad_id': 'TEXT',
            'creative_name': 'TEXT',
            'reach': 'INTEGER',
            'frequency': 'REAL',
            'unique_clicks': 'INTEGER',
            'unique_ctr': 'REAL',
            'revenue': 'REAL'
        }
        
        for col, col_type in new_columns.items():
            if col not in columns:
                print(f"Adding '{col}' column...")
                cursor.execute(f"ALTER TABLE marketing_metrics ADD COLUMN {col} {col_type}")
            else:
                print(f"'{col}' column already exists.")
                
        conn.commit()
        print("Migration completed successfully.")
        
    except Exception as e:
        print(f"Migration failed: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate()
