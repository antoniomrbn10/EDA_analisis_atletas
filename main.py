from src.config import RAW_PATH, OUT_PATH
from src.io import load_csv
from src.cleaning import limpieza
from src.features import nuevas_variables
from src.utils import assert_columns


def main():
    df = load_csv(RAW_PATH)
    df = limpieza(df)
    df = nuevas_variables(df)
    columnas_criticas = ['Sleep_Duration_Hours', 'Caffeine_Intake_mg', 'Stress_Level', 'Recovery_Score']
    assert_columns(df, columnas_criticas)


    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_PATH, index=False)
    print(f"Saved: {OUT_PATH}")


if __name__ == "__main__":
    main()
