## Plantilla de README

### 1) Objetivo
- El objetivo de este proyecto es realizar un Análisis Exploratorio de Datos (EDA) reproducible sobre un conjunto de datos de atletas para entender cómo influyen factores diarios (como las horas de sueño, el consumo de cafeína, el estrés y el tipo de entrenamiento) en la capacidad de recuperación final (`Recovery_Score`) y en sus variables biométricas (ritmo cardíaco en reposo y HRV).

### 2) Dataset
- Fuente: Archivo CSV de obtenido de Kaggle (athlete_recovery_synthetic.csv)
- Nº filas/columnas: 8379 filas y 19 columnas
- Variables clave: `Sleep_Duration_Hours`, `Caffeine_Intake_mg`, `Stress_Level`, `Resting_Heart_Rate`, `HRV_ms`, `Training_Type`, `Recovery_Score`.

### 3) Preguntas
- 1. ¿Existe una relación real entre las horas de sueño (`Sleep_Duration_Hours`) y la puntuación de recuperación (`Recovery_Score`)?
- 2. ¿Qué tipo de entrenamiento (`Training_Type`) genera mayor dolor muscular (`Muscle_Soreness`)?
- 3. ¿Tienen las mujeres y los hombres (`Gender`) diferentes comportamientos o niveles promedio de recuperación ante intensidades de entrenamiento similares?
- 4. ¿Cómo afecta el nivel de estrés y el consumo de cafeína al ritmo cardíaco en reposo (`Resting_Heart_Rate`)?

### 4) Data issues & fixes
1. **Valores nulos en sueño (`Sleep_Duration_Hours`):** Faltan 604 registros de horas de sueño. *Solución:* Se imputarán utilizando la mediana/media de horas de sueño según el nivel de estrés. Usaremos la mediana en vez de la media porque esta última puede verse alterada por datos extremos, algo muy probable en un dataset con gran cantidad de datos
2. **Registros erróneos en recuperación (`Recovery_Score`):** Presencia de valores mínimos de `0.0`. *Solución:* Al inicio la solución que pensaba era reemplazar los valores = 0 por el más cercano a 0 pero comprobé que el más cercano era 0.1. Por tanto no tenía mucho sentido, asi que la solución será reemplazar todos los valores menores a 5 por 5, siendo así un valor razonable dentro de lo que cabe.
3. **Dato faltante aislado en intensidad (`Training_Intensity`):** Falta 1 único registro. *Solución:* Se completará con la moda.

### 5) Pipeline
- raw → clean → features → viz → (export opcional a `data/processed/`)

### 6) Hallazgos
- Insight 1: Hemos indagado para ver una posible relación con los valores nulos de sueño y el nivel de estrés. Cuando el dato de sueño no está, el 57.95% de los atletas tienen un estrés Alto (High). En cambio, en los días con sueño registrado, el estrés alto solo aparece en el 20.23% de los casos. 
**Conclusión:** Existe un sesgo de registro por estrés y fatiga. Cuando el atleta pasa una noche horrible, está estresadísimo y su energía es mínima, tiende a no registrar sus horas de sueño (o su dispositivo inteligente falla debido a la alta inquietud nocturna provocada por el estrés).

- Insight 2: Hemos observado 425 valores con Recovery_Score = 0. Es imposible que la recuperación sea de 0. Un deportista que entrene a diario no puede no recuperarse absolutamente nada. Es un error o bien de fallo del dispositivo con el que se miden las métricas (por ejemplo un reloj) o introducido deliberadamente por el creador del dataset.

### 6) Conclusiones
**Conclusión Pregunta/Gráfico 1 (Sueño vs. Recuperación):** El descanso nocturno es el factor más determinante para el deportista; existe una fuerte correlación lineal positiva (0.61) que demuestra que a mayores horas de sueño, la puntuación de recuperación aumenta de forma directa y predecible.
- **Conclusión Pregunta/Gráfico 2 (Tipo de Entrenamiento vs. Dolor Muscular):** El desgaste físico es selectivo según la disciplina; las sesiones de fuerza (Strength) y HIIT generan, con diferencia, los niveles promedio más altos de dolor muscular, mientras que el Yoga y el descanso (Rest) presentan los niveles mínimos.
- **Conclusión Pregunta/Gráfico 3 (Intensidad y Recuperación por Género):** No existe una brecha de género en la adaptación fisiológica; al analizar el índice de intensidad frente a la recuperación, las distribuciones de atletas masculinos, femeninos y no binarios se solapan por completo, demostrando la misma capacidad promedio de asimilación de cargas.
- **Conclusión Pregunta/Gráfico 4 (Matriz de Correlación - Estrés, Cafeína y Pulso):** El ritmo cardíaco en reposo está ligado a la tensión psicológica, no a los estimulantes; el estrés presenta una correlación positiva (0.26) con las pulsaciones basales, mientras que el impacto directo de la cafeína es prácticamente nulo (0.06). Además, los días de mayor estrés coinciden levemente con un mayor consumo de café (0.20).

### 7) Estructura del proyecto
- `src/` contiene funciones reutilizables (`io`, `cleaning`, `features`, `viz`)
- `main.py` ejecuta el pipeline end-to-end

### 8) Cómo ejecutar
- `pip install -r requirements.txt`
- Ejecutar pipeline: `python main.py`
- (Opcional) Abrir y ejecutar: `notebooks/eda.ipynb`

## Estructura recomendada del proyecto

Regla: el notebook **explica** y **orquesta**. El código repetible va a `src/`.

Estructura sugerida:

```
project/
├── main.py
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── eda.ipynb
├── src/
│   ├── __init__.py
│   ├── io.py
│   ├── cleaning.py
│   ├── config.py
│   ├── features.py
│   ├── viz.py
│   └── utils.py
├── README.md
├── .gitignore
└── requirements.txt

```