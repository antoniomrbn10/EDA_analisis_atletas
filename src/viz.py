import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def grafico_univariado_numerico(df, variables_numericas, save_path=None):
   
    df_viz= df.copy()

    for col in variables_numericas:
        if col in df.columns:
            
            fig, axes = plt.subplots(1, 2, figsize=(14, 4))
            
            sns.histplot(data=df, x=col, kde=True, ax=axes[0])
            axes[0].set_title(f'Distribución de {col}', fontsize=11, fontweight='bold')
            axes[0].set_xlabel(col)
            axes[0].set_ylabel('Frecuencia')
            
            sns.boxplot(data=df, x=col, ax=axes[1], color='tomato')
            axes[1].set_title(f'Boxplot de {col}', fontsize=11, fontweight='bold')
            axes[1].set_xlabel(col)
            
            plt.tight_layout()
            if save_path:
                plt.savefig(os.path.join(save_path, f'univariado_num_{col}.png'), dpi=300)
            plt.show()

    return df_viz

def grafico_univariado_categorico(df, variables_categoricas, save_path=None):
    
    df_viz= df.copy()

    for col in variables_categoricas:
        if col in df.columns:
            fig, ax = plt.subplots(figsize=(6, 3))
            orden_barras = df[col].value_counts().index
            
            sns.countplot(data=df, x=col, order=orden_barras, ax=ax)
            
            ax.set_title(f'Frecuencia de registros por {col}', fontsize=12, fontweight='bold')
            ax.set_xlabel(col)
            ax.set_ylabel('Cantidad de Registros')
            
            plt.tight_layout()
            if save_path:
                plt.savefig(os.path.join(save_path, f'univariado_{col}.png'), dpi=300)
            plt.show()

    return df_viz

def grafico_sueño_vs_recuperacion(df, save_path=None):
    """Responde a la Pregunta 1: Relación entre Horas de Sueño y Recuperación."""
    
    df_viz = df.copy()

    fig, ax = plt.subplots(figsize=(7, 4))
    
    sns.regplot(data=df, x='Sleep_Duration_Hours', y='Recovery_Score', ax=ax,
                scatter_kws={'alpha':0.5}, line_kws={'color':'red'})
    
    ax.set_title('Relación entre Horas de Sueño y Puntuación de Recuperación', fontsize=12, fontweight='bold')
    ax.set_xlabel('Horas de Sueño (Sleep_Duration_Hours)')
    ax.set_ylabel('Puntuación de Recuperación (Recovery_Score)')
    
    plt.tight_layout()
    if save_path:
        plt.savefig(os.path.join(save_path, 'bivariado_sueño_recuperacion.png'), dpi=300)
    plt.show()
    return df_viz

def grafico_dolor_muscular(df, save_path=None):
    """Responde a la Pregunta 2: Tipo de Entrenamiento vs Dolor Muscular."""
    df_viz = df.copy()

    fig, ax = plt.subplots(figsize=(7, 4))
    orden_entrenamientos = ['HIIT', 'Strength', 'Cardio', 'Yoga', 'Rest']
    
    sns.barplot(data=df, x='Training_Type', y='Muscle_Soreness', order=orden_entrenamientos, ax=ax)
    
    ax.set_title('Dolor Muscular Medio según el Tipo de Entrenamiento', fontsize=12, fontweight='bold')
    ax.set_xlabel('Tipo de Entrenamiento (Training_Type)')
    ax.set_ylabel('Nivel de Dolor Muscular (Muscle_Soreness)')
    
    plt.tight_layout()
    if save_path:
        plt.savefig(os.path.join(save_path, 'bivariado_dolor_entrenamiento.png'), dpi=300)
    plt.show()
    return df_viz

def grafico_genero(df, save_path=None):

    """Responde a la Pregunta 3: Impacto del índice de intensidad en la recuperación por Género."""
    df_viz = df.copy()

    fig, ax = plt.subplots(figsize=(10, 6))
    
    sns.scatterplot(data=df, x='Training_Intensity_Index', y='Recovery_Score', hue='Gender', alpha=0.6, ax=ax)
    
    ax.set_title('Impacto del Índice de Intensidad Ajustado en la Recuperación por Género', fontsize=12, fontweight='bold')
    ax.set_xlabel('Índice de Intensidad por Entrenamiento (Variable Creada)')
    ax.set_ylabel('Puntuación de Recuperación (Recovery_Score)')
    ax.legend(title='Género')
    
    plt.tight_layout()
    if save_path:
        plt.savefig(os.path.join(save_path, 'bivariado_recuperacion_genero.png'), dpi=300)
    plt.show()
    return df_viz

def grafico_matriz_correlacion(df, save_path=None):
    """Responde a la Pregunta 4: Matriz de Correlación (Estrés, Cafeína y Sistema Cardiovascular)."""

    df_corr = df.copy()
    mapa_estres = {'Low': 1, 'Medium': 2, 'High': 3}
    if 'Stress_Level' in df_corr.columns and df_corr['Stress_Level'].dtype == 'object':
        df_corr['Stress_Level'] = df_corr['Stress_Level'].map(mapa_estres)
    
    columnas_correlacion = ['Stress_Level', 'Caffeine_Intake_mg', 'Resting_Heart_Rate', 'Sleep_Duration_Hours', 'Recovery_Score']
    
    columnas_validas = [c for c in columnas_correlacion if c in df_corr.columns]
    
    matriz_corr = df_corr[columnas_validas].corr()
    
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(matriz_corr, annot=True, cmap='coolwarm', fmt=".2f", vmin=-1, vmax=1, square=True, ax=ax)
    
    ax.set_title('Matriz de Correlación: Estrés, Cafeína y Sistema Cardiovascular', fontsize=12, fontweight='bold')
    
    plt.tight_layout()
    if save_path:
        plt.savefig(os.path.join(save_path, 'correlacion_heatmap.png'), dpi=300)
    plt.show()

    return df_corr





