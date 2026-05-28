import pandas as pd


def nuevas_variables (df):  
    
    df_feats = df.copy()
    
    # 1. Rangos de Edad (Junior, Senior, Veterano)
    cortes = [17, 23, 34, 42]
    etiquetas = ['Junior', 'Senior', 'Veterano']
    df_feats['Age_Group'] = pd.cut(df_feats['Age'], bins=cortes, labels=etiquetas)
    
    # 2. Indice de intensidad ajustado por tipo de entrenamiento
    peso_entrenamiento = {
       'HIIT': 1.5,
       'Strength': 1.2,
       'Cardio': 1.2,
       'Yoga': 0.8,
       'Rest': 0.5
    }
    df_feats['Training_Intensity_Index'] = df_feats['Training_Intensity'] * df_feats['Training_Type'].map(peso_entrenamiento)

    # 3. Ratio de calidad de la recuperación por hora de sueño
    df_feats['Recovery_Sleep_Ratio'] = df_feats['Recovery_Score'] / df_feats['Sleep_Duration_Hours']

    return df_feats


