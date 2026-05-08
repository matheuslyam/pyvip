import pandas as pd
import logging
from datetime import datetime
from sqlalchemy.orm import Session
from domain.models import MarketingMetric, PlatformEnum

class MarketingImporter:
    def __init__(self, db: Session):
        self.db = db

    def process_csv(self, file_buffer, tenant_id: str):
        """
        Parses the CSV buffer and saves data to the database.
        Returns (success_count, error_message).
        """
        try:
            # Read CSV (Try reading with simple settings first)
            # CRITICAL: Use dtype=str to prevent Pandas from interpreting "3.613" as 3.613 (float)
            try:
                df = pd.read_csv(file_buffer, encoding='utf-8', dtype=str)
            except UnicodeDecodeError:
                file_buffer.seek(0)
                df = pd.read_csv(file_buffer, encoding='latin1', dtype=str)
                
            # Basic cleanup
            df.columns = [c.strip() for c in df.columns]
            
            # --- VALIDATION: Check required columns ---
            required_cols = ['Dia', 'Nome da campanha']
            missing = [c for c in required_cols if c not in df.columns]
            if missing:
                return 0, f"Colunas obrigatórias ausentes: {', '.join(missing)}"

            # --- PRE-PROCESSING & AGGREGATION ---
            # 1. Standardize text columns
            df['Dia'] = df['Dia'].astype(str).str.strip()
            df['Nome da campanha'] = df['Nome da campanha'].astype(str).str.strip()
            
            # 2. Filter invalid rows
            df = df[
                (df['Dia'].notna()) & 
                (df['Dia'] != '') & 
                (~df['Dia'].str.lower().str.contains('total'))
            ]
            
            # 3. Convert Metrics (Strict Parsing)
            # Use apply with checks to handle strings correctly
            df['spend'] = df['Valor usado (BRL)'].apply(self._parse_currency)
            df['impressions'] = df['Impressões'].apply(self._parse_int)
            
            # MAPPING UPDATE:
            # 'Cliques no link únicos' -> link_clicks (Unique)
            # 'Cliques no link' -> clicks (Total, used for CTR)
            # Fallback: If 'Cliques no link' not present, use Unique
            
            if 'Cliques no link' in df.columns:
                df['clicks'] = df['Cliques no link'].apply(self._parse_int)
            else:
                 df['clicks'] = df['Cliques no link únicos'].apply(self._parse_int)

            df['link_clicks'] = df['Cliques no link únicos'].apply(self._parse_int)
            df['conversions'] = df['Resultados'].apply(self._parse_int)
            df['cpr'] = df['Custo por resultado'].apply(self._parse_currency)
            
            # 4. GroupBy to Aggregate (Daily Totals per Campaign)
            # This solves "Multiple Rows per Campaign" issues (e.g. AdSet breakdown in CSV)
            # The database grain is (Tenant, Date, Campaign, Platform)
            
            # We also need to keep metadata like 'conversion_type'
            # For non-numeric, we take the first value
            agg_df = df.groupby(['Dia', 'Nome da campanha']).agg({
                'spend': 'sum',
                'impressions': 'sum',
                'link_clicks': 'sum',
                'clicks': 'sum',
                'conversions': 'sum',
                'cpr': 'mean', 
                'Tipo de resultado': 'first' # Keep the first one found
            }).reset_index()
            
            count = 0
            
            for index, row in agg_df.iterrows():
                # Parse Date
                try:
                    date_val = datetime.strptime(str(row['Dia']), '%Y-%m-%d').date()
                except ValueError:
                    continue 

                campaign_name = row['Nome da campanha']
                
                # --- UPSERT LOGIC ---
                metric = self.db.query(MarketingMetric).filter(
                    MarketingMetric.tenant_id == tenant_id,
                    MarketingMetric.platform == PlatformEnum.FB,
                    MarketingMetric.date == date_val,
                    MarketingMetric.campaign_name == campaign_name
                ).first()

                if not metric:
                    metric = MarketingMetric(
                        tenant_id=tenant_id,
                        platform=PlatformEnum.FB,
                        date=date_val,
                        campaign_name=campaign_name
                    )
                    self.db.add(metric)
                    count += 1
                
                # Update fields with aggregated values
                metric.spend = row['spend']
                metric.impressions = row['impressions']
                metric.link_clicks = row['link_clicks']
                metric.clicks = row['clicks'] # Map to general clicks (Total)
                metric.conversions = row['conversions']
                metric.conversion_type = row.get('Tipo de resultado', '')
                
                # Recalculate CPR from aggregated data for accuracy
                if metric.conversions > 0:
                    metric.cpr = metric.spend / metric.conversions
                else:
                    metric.cpr = 0.0
                    
                metric.updated_at = datetime.utcnow()
                
            self.db.commit()
            return count, None

        except Exception as e:
            self.db.rollback()
            logging.error(f"CSV Import Failed: {e}")
            return 0, str(e)

    def _parse_currency(self, val):
        """Parse 'R$ 1.023,15' to 1023.15"""
        if pd.isna(val): return 0.0
        s = str(val).replace('R$', '').replace(' ', '').strip()
        # Brazilian format: dot is likely thousands, comma is decimal
        # BUT the sample user provided showed "1023.15" in their request text but csv usually has commas.
        # Let's check the CSV sample again via file view? 
        # Actually user said: "The sample shows dots for decimals (e.g., 1023.15), which is perfect." 
        # Wait, looking at the file read output earlier: "R$ 96,25" (comma).
        # User said "The sample shows dots... perfect" might be referring to my prompt or their misunderstanding.
        # File output Step 150: "R$ 96,25". It uses COMMA for decimal.
        # So I must handle comma.
        
        s = s.replace('.', '') # Remove thousands separator
        s = s.replace(',', '.') # Convert decimal
        try:
            return float(s)
        except:
            return 0.0

    def _parse_int(self, val):
        """Parse '3.613' to 3613 (String) or 25.0 to 25 (Float)"""
        if pd.isna(val): return 0
        if isinstance(val, (int, float)):
            return int(val)
        
        s = str(val).replace('.', '').strip() # Remove thousands dot
        try:
            return int(s)
        except:
            return 0
