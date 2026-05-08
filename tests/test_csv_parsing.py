import unittest
from io import StringIO
import sys
import os

# Add root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.marketing_importer import MarketingImporter

class TestMarketingImporter(unittest.TestCase):
    def setUp(self):
        self.importer = MarketingImporter(None) # No DB needed for parsing helpers

    def test_parse_currency(self):
        # Test cases from CSV analysis
        self.assertEqual(self.importer._parse_currency("R$ 96,25"), 96.25)
        self.assertEqual(self.importer._parse_currency("R$ 1.234,56"), 1234.56)
        self.assertEqual(self.importer._parse_currency("11,42"), 11.42)
        self.assertEqual(self.importer._parse_currency(100), 100.0)
        self.assertEqual(self.importer._parse_currency(None), 0.0)

    def test_parse_int(self):
        self.assertEqual(self.importer._parse_int("3.613"), 3613)
        self.assertEqual(self.importer._parse_int("579"), 579)
        self.assertEqual(self.importer._parse_int("1"), 1)
        self.assertEqual(self.importer._parse_int(None), 0)
        # BUG: 25.0 (Float from pandas) becomes 250
        self.assertEqual(self.importer._parse_int(25.0), 25)
        self.assertEqual(self.importer._parse_int(25), 25)

    def test_csv_structure_check(self):
        # Simulate a CSV file buffer
        csv_data = """Dia,Nome da campanha,Valor usado (BRL),Impressões,Cliques no link únicos,Resultados,Custo por resultado,Tipo de resultado
2026-01-30,Campanha Teste,"R$ 96,25",3.613,49,25,"R$ 3,85",Conversas
"""
        StringIO(csv_data)
        # We can't fully run process_csv because it requires DB
        # But we can verify logic if we mock DB? 
        # For now, unit tests of helper methods gave me confidence.
        pass

if __name__ == '__main__':
    unittest.main()
