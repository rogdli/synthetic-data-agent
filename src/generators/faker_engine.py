from faker import Faker
import pandas as pd
import random
from typing import Dict, Any
from src.generators.correlations import DataCorrelator 

class FakerEngine:
    def __init__(self, locale: str = "es_AR"):
        self.fake = Faker(locale)
    
    def generate_data(self, schema: Dict[str, Any]) -> pd.DataFrame:
        num_rows = schema.get("num_rows", 100)
        columns = schema.get("columns", [])
        
        data = []
        for _ in range(num_rows):
            row = {}
            for col in columns:
                col_name = col.get("name")
                faker_method = col.get("faker_method")
                dtype = col.get("type", "string")
                constraints = col.get("constraints", {})
                
                if "elements" in constraints and isinstance(constraints["elements"], list):
                    value = random.choice(constraints["elements"])
                else:
                    value = self._get_faker_value(faker_method, dtype)
                    
                    if dtype in ["integer", "float"] and constraints:
                        min_val = constraints.get("min")
                        max_val = constraints.get("max")
                        if min_val is not None and max_val is not None:
                            try:
                                if dtype == "integer":
                                    value = random.randint(int(min_val), int(max_val))
                                else:
                                    value = random.uniform(float(min_val), float(max_val))
                                    value = round(value, 2)
                            except:
                                pass 

                row[col_name] = value
            data.append(row)
            
        df = pd.DataFrame(data)
        
        df = DataCorrelator.apply_correlations(df)

        return df

    def _get_faker_value(self, method_name: str, dtype: str) -> Any:
        if not method_name:
            if dtype == "integer": return self.fake.random_int()
            return self.fake.word()

        try:
            method_clean = method_name.lower().strip()

            if method_clean in ["name_female", "female_name"]:
                return f"{self.fake.first_name_female()} {self.fake.last_name()}"
            if method_clean in ["name_male", "male_name"]:
                return f"{self.fake.first_name_male()} {self.fake.last_name()}"
            if method_clean in ["name", "full_name"]:
                return f"{self.fake.first_name()} {self.fake.last_name()}"

            if "date" in method_clean or "fecha" in method_clean:
                return self.fake.date_between(start_date='-5y', end_date='today')

            if hasattr(self.fake, method_name):
                return getattr(self.fake, method_name)()
            
            if "email" in method_clean: return self.fake.email()
            if "country" in method_clean: return self.fake.country()
            
            return self.fake.word()
            
        except Exception:
            return None