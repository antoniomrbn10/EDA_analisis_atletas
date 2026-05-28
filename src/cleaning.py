import pandas as pd

def limpieza(df):
    
    df_clean = df.copy()
    
    # 1. Limpieza de Recovery_Score (Umbral biológico mínimo de 5.0%)
    df_clean.loc[df_clean['Recovery_Score'] < 5, 'Recovery_Score'] = 5.0
    
    # 2. Limpieza de Sleep_Duration_Hours (Mediana condicionada al estrés)
    medianas_por_estres = df_clean.groupby('Stress_Level')['Sleep_Duration_Hours'].median()
    df_clean['Sleep_Duration_Hours'] = df_clean['Sleep_Duration_Hours'].fillna(
        df_clean['Stress_Level'].map(medianas_por_estres)
    )
    
    # 3. Limpieza de Training_Intensity (Imputación por la Moda)
    moda_intensidad = df_clean['Training_Intensity'].mode()[0]
    df_clean['Training_Intensity'] = df_clean['Training_Intensity'].fillna(moda_intensidad)
    
    # Devolvemos el DataFrame completamente limpio
    return df_clean
