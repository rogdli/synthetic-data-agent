"""
Data Correlation Logic
Maneja la coherencia entre columnas:
1. Edad vs Fecha de Nacimiento
2. Seniority (Puesto) vs Salario
"""
import pandas as pd
import random
from datetime import date, timedelta
import re

class DataCorrelator:
    @staticmethod
    def apply_correlations(df: pd.DataFrame) -> pd.DataFrame:
        """
        Orquesta todas las correcciones lógicas.
        """
        if df.empty: return df

        # Aplicar correcciones en orden
        df = DataCorrelator._sync_age_dob(df)
        df = DataCorrelator._sync_salary_seniority(df)
        
        return df

    @staticmethod
    def _sync_age_dob(df: pd.DataFrame) -> pd.DataFrame:
        """Sincroniza Edad con Fecha de Nacimiento"""
        age_cols = [c for c in df.columns if any(x in c.lower() for x in ["edad", "age", "anos"])]
        dob_cols = [c for c in df.columns if any(x in c.lower() for x in ["nacimiento", "birth", "dob"])]
        
        if age_cols and dob_cols:
            age_col = age_cols[0]
            dob_col = dob_cols[0]
            today = date.today()
            
            def calculate_dob(row):
                try:
                    age = int(row[age_col])
                    birth_year = today.year - age
                    d1 = date(birth_year, 1, 1)
                    d2 = date(birth_year, 12, 31)
                    days_between = (d2 - d1).days
                    return d1 + timedelta(days=random.randrange(days_between))
                except:
                    return row[dob_col]

            df[dob_col] = df.apply(calculate_dob, axis=1)
        return df

    @staticmethod
    def _sync_salary_seniority(df: pd.DataFrame) -> pd.DataFrame:
        """
        Ajusta el salario basándose en palabras clave del puesto.
        Junior/Trainee -> Rango Bajo
        Senior/Lead/Manager -> Rango Alto
        """
        # 1. Buscar columnas candidatas
        job_cols = [c for c in df.columns if any(x in c.lower() for x in ["puesto", "job", "role", "cargo", "position"])]
        salary_cols = [c for c in df.columns if any(x in c.lower() for x in ["salario", "salary", "sueldo", "income"])]

        if job_cols and salary_cols:
            job_col = job_cols[0]
            sal_col = salary_cols[0]
            
            # Definimos multiplicadores o rangos forzados
            def adjust_salary(row):
                job_title = str(row[job_col]).lower()
                current_salary = row[sal_col]
                
                # Si no es numérico, devolver como está
                try:
                    val = float(current_salary)
                except:
                    return current_salary

                # Lógica de Ajuste
                if any(x in job_title for x in ["junior", "jr", "trainee", "becario", "assistant"]):
                    # Forzamos al 30% inferior de un salario típico o un rango fijo bajo
                    # Si el salario generado fue 100k, lo bajamos a 30k-50k
                    return round(random.uniform(25000, 55000), 2)
                
                elif any(x in job_title for x in ["senior", "sr", "lead", "manager", "director", "jefe"]):
                    # Forzamos rango alto
                    return round(random.uniform(90000, 180000), 2)
                
                elif any(x in job_title for x in ["mid", "ssr", "analyst"]):
                    # Rango medio
                    return round(random.uniform(55000, 90000), 2)
                
                return val # Si no coincide, deja el random original

            print(f"💰 Ajustando {sal_col} basado en {job_col}...")
            df[sal_col] = df.apply(adjust_salary, axis=1)
            
        return df