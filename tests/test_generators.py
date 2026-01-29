import unittest
import pandas as pd
from src.generators.faker_engine import FakerEngine

class TestFakerEngine(unittest.TestCase):
    
    def setUp(self):
        """Se ejecuta antes de cada test"""
        self.engine = FakerEngine()

    def test_generate_simple_data(self):
        """Prueba que genere la cantidad correcta de filas y columnas"""
        schema = {
            "num_rows": 10,
            "columns": [
                {"name": "nombre", "type": "string", "faker_method": "name"},
                {"name": "edad", "type": "integer", "constraints": {"min": 18, "max": 90}}
            ]
        }
        
        df = self.engine.generate_data(schema)
        
        # Aseveraciones (Asserts)
        self.assertEqual(len(df), 10, "Debería generar 10 filas")
        self.assertEqual(len(df.columns), 2, "Debería tener 2 columnas")
        self.assertTrue("nombre" in df.columns)
        self.assertTrue("edad" in df.columns)

    def test_numeric_constraints(self):
        """Prueba que respete los rangos numéricos"""
        schema = {
            "num_rows": 50,
            "columns": [
                {"name": "edad", "type": "integer", "constraints": {"min": 10, "max": 20}}
            ]
        }
        df = self.engine.generate_data(schema)
        
        min_age = df["edad"].min()
        max_age = df["edad"].max()
        
        self.assertGreaterEqual(min_age, 10)
        self.assertLessEqual(max_age, 20)

if __name__ == '__main__':
    unittest.main()