
import unittest
from unittest.mock import MagicMock, patch
import sys
import os
from datetime import date

# Add project root
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.models import Base, MarketingMetric, Integration, PlatformEnum
from services.facebook_service import FacebookService
from services.analytics_service import AnalyticsService
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

class TestFacebookMetrics(unittest.TestCase):
    def setUp(self):
        # Setup In-Memory DB
        self.engine = create_engine('sqlite:///:memory:')
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        self.db = self.Session()
        
    def tearDown(self):
        self.db.close()
        
    @patch('services.facebook_service.FacebookAdsApi')
    @patch('services.facebook_service.AdAccount')
    def test_fetch_and_sync_metrics(self, mock_ad_account, mock_fb_api):
        # 1. Setup Mock FB Response
        mock_account_instance = MagicMock()
        mock_ad_account.return_value = mock_account_instance
        
        # Sample response from API (simulating what we expect)
        mock_insights = [
            {
                'date_start': '2023-10-01',
                'campaign_id': '123',
                'campaign_name': 'Test Campaign',
                'adset_id': '456',
                'adset_name': 'Test AdSet',
                'spend': '100.0',
                'impressions': '1000',
                'clicks': '50', # All clicks
                'inline_link_clicks': '20', # Link clicks (User Real Data = 510)
                'actions': [
                    {'action_type': 'onsite_conversion.messaging_conversation_started_7d', 'value': '5'},
                ],
                'reach': '800',
                'frequency': '1.25',
                'unique_inline_link_clicks': '18',
                'unique_inline_link_click_ctr': '2.25'
            }
        ]
        mock_account_instance.get_insights.return_value = mock_insights
        
        # 2. Test FacebookService Fetch
        service = FacebookService("token", "act_123")
        data = service.fetch_daily_insights(days=1, level='card') # level doesn't matter for mock
        
        self.assertEqual(len(data), 1)
        record = data[0]
        self.assertEqual(record['adset_name'], 'Test AdSet')
        
        # 3. Test AnalyticsService Sync
        # Create Integration
        integration = Integration(tenant_id="test_tenant", platform=PlatformEnum.FB, ad_account_id="act_123", access_token="enc_token")
        self.db.add(integration)
        self.db.commit()
        
        analytics = AnalyticsService(self.db)
        
        # Mock decrypt
        with patch('services.analytics_service.decrypt_value', return_value="token"):
            with patch('services.analytics_service.FacebookService') as MockFBService:
                mock_fb_instance = MockFBService.return_value
                mock_fb_instance.fetch_daily_insights.return_value = data
                
                success, msg = analytics.sync_facebook_data(integration)
                self.assertTrue(success)
                
        # 4. Verify DB Storage
        metric = self.db.query(MarketingMetric).first()
        self.assertIsNotNone(metric)
        self.assertEqual(metric.adset_name, 'Test AdSet')
        
        # 5. Test Performance Data Retrieval & Table Logic
        start_date = date(2023, 10, 1)
        end_date = date(2023, 10, 1)
        df = analytics.get_performance_data("test_tenant", start_date, end_date)
        
        self.assertFalse(df.empty)
        row = df.iloc[0]
        self.assertEqual(row['AdSet_Name'], 'Test AdSet')
        self.assertEqual(row['Link_Clicks'], 20)
        
        # Verify Table Logic (Simulation of app.py)
        # GroupBy Campaign & AdSet
        df_table = df.groupby(['Campaign_Name', 'AdSet_Name'], as_index=False).agg({
            'Spend': 'sum',
            'Impressions': 'sum',
            'Link_Clicks': 'sum',
            'Revenue': 'sum'
        })
        # Calc CTR = Link_Clicks / Impressions
        df_table['CTR'] = (df_table['Link_Clicks'] / df_table['Impressions']) * 100
        
        t_row = df_table.iloc[0]
        self.assertEqual(t_row['Link_Clicks'], 20)
        self.assertEqual(t_row['CTR'], 2.0) # 20 / 1000 * 100
        
        print("\nTest passed successfully!")

if __name__ == '__main__':
    unittest.main()
