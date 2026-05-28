import pandas as pd

def assert_columns(df: pd.DataFrame, columnas_requeridas: list = None):
    """
    Valida que el DataFrame contenga las columnas críticas 
    antes de iniciar el proceso de visualización o procesamiento.
    """
    
    if columnas_requeridas is None:
        columnas_requeridas = ['Recovery_Score', 'Sleep_Duration_Hours', 'Stress_Level']
        
    for col in columnas_requeridas:
        assert col in df.columns, f"🚨 ERROR CRÍTICO: Falta la columna requerida '{col}' en el dataset."
        
    print(f"✅ Validación exitosa: Las {len(columnas_requeridas)} columnas críticas están presentes.")
    return True