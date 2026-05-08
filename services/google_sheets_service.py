import pandas as pd
import logging
from datetime import datetime

class GoogleSheetsService:
    def __init__(self):
        pass

    def fetch_from_public_url(self, url: str):
        """
        Reads a public Google Sheet (CSV format) and returns a list of dictionaries.
        Expected Columns (Case Insensitive): Date, Campaign, Spend, Impressions, Clicks.
        URL format: https://docs.google.com/spreadsheets/d/.../export?format=csv
        """
        try:
            # Ensure URL is in CSV export format if it's a standard edit link
            if "/edit" in url:
                csv_url = url.split("/edit")[0] + "/export?format=csv"
            else:
                csv_url = url

            df = pd.read_csv(csv_url)
            
            # Normalize columns to lower case and strip spaces
            df.columns = [str(c).strip().lower() for c in df.columns]
            
            final_data = []
            
            # Identify columns
            col_date = next((c for c in df.columns if 'date' in c or 'data' in c), None)
            
            col_campaign = next((c for c in df.columns if 'campaign' in c or 'campanha' in c), None)
            
            # Metric columns candidates
            cols_spend = [c for c in df.columns if any(k in c for k in ['spend', 'cost', 'valor', 'investimento', 'gasto'])]
            cols_impressions = [c for c in df.columns if any(k in c for k in ['impressions', 'impressoes', 'views'])]
            cols_clicks = [c for c in df.columns if any(k in c for k in ['clicks', 'cliques'])]
            
            if not col_date:
                logging.warning("No Date column found in Sheet.")
                return []

            for index, row in df.iterrows():
                record = {}
                
                # 1. DATE PARSING
                raw_date = row[col_date]
                date_val = None
                
                if pd.isna(raw_date) or str(raw_date).strip() == '':
                    continue
                    
                try:
                    # Try pandas standard (ISO, US)
                    date_val = pd.to_datetime(raw_date, dayfirst=True).strftime('%Y-%m-%d')
                except:
                    # Try manual BR format
                    try:
                        date_val = datetime.strptime(str(raw_date), '%d/%m/%Y').strftime('%Y-%m-%d')
                    except:
                        pass # Skip invalid
                
                if not date_val:
                    continue

                record['date'] = date_val
                
                # 2. CAMPAIGN
                if col_campaign:
                    record['campaign_name'] = str(row[col_campaign])
                else:
                    record['campaign_name'] = 'Manual Campaign'
                
                # 3. METRICS
                record['spend'] = self._get_max_val(row, cols_spend, is_float=True)
                record['impressions'] = self._get_max_val(row, cols_impressions, is_float=False)
                record['clicks'] = self._get_max_val(row, cols_clicks, is_float=False)
                record['link_clicks'] = record['clicks'] # Simplify for now
                
                final_data.append(record)
                
            return final_data

        except Exception as e:
            logging.error(f"Error reading Google Sheet: {e}")
            raise e

    def _get_max_val(self, row, candidates, is_float=True):
        """
        Tries to find a value in candidate columns. 
        If multiple exist, takes the first valid one.
        """
        for c in candidates:
            val = row[c]
            if pd.isna(val) or val == '':
                continue
            
            parsed = self._parse_number(val, is_float)
            if parsed is not None:
                return parsed
        return 0.0 if is_float else 0

    def _parse_number(self, val, is_float=True):
        """
        Robust parser for "R$ 1.000,00" or "1,000.00" or "1000".
        Assumes BR format (comma decimal) if comma and dot both exist and dot index < comma index.
        Or simple logic: Remove all non-numeric except last separator?
        Let's try a simpler approach for mixed inputs.
        """
        s_val = str(val).strip()
        s_val = s_val.replace('R$', '').replace('$', '').strip()
        
        try:
             # Standard float conversion if clean
             return float(s_val) if is_float else int(float(s_val))
        except:
            pass
            
        # Handle "1.000,00" (BR) vs "1,000.00" (US)
        # Heuristic: last punctuation is decimal
        if ',' in s_val and '.' in s_val:
            if s_val.rfind(',') > s_val.rfind('.'):
                # BR Style: 1.000,00
                s_val = s_val.replace('.', '').replace(',', '.')
            else:
                # US Style: 1,000.00
                s_val = s_val.replace(',', '')
        elif ',' in s_val:
            # "1000,00" (BR) or "1,000" (US int).
            # If 2 decimals, likely BR. If 3, likely US thousand.
            # Ambiguous. Let's assume BR for this project Context (Brazil).
            s_val = s_val.replace(',', '.')
        
        try:
            val_f = float(s_val)
            return val_f if is_float else int(val_f)
        except:
            return 0.0 if is_float else 0
