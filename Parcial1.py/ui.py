from typing import Tuple, List, Dict
import pandas as pd
from utils import pick_first_existing, compute_column_widths, format_row

HEADERS = ["Ciudad de ubicación", "Departamento", "Edad", "Tipo", "Estado", "País de procedencia"]

CANDIDATES = {
    "Ciudad de ubicación": ["ciudad_de_ubicaci_n", "ciudad_de_ubicacion", "ciudad_municipio_nom"],
    "Departamento": ["departamento", "departamento_nom"],
    "Edad": ["edad"],
    "Tipo": ["tipo", "fuente_tipo_contagio"],
    "Estado": ["estado", "atenci_n", "atencion"],
    "País de procedencia": ["pais_de_procedencia", "pais_viajo_1", "pais_viajo_1_nom"],
}

def pedir_parametros() -> Tuple[str, int]:
    dep = input("Ingrese el nombre del Departamento a consultar (ej. 'Antioquia'): ").strip()
    while not dep:
        print("El departamento no puede estar vacío.")
        dep = input("Ingrese el nombre del Departamento: ").strip()

    while True:
        raw = input("Ingrese el número de registros a consultar (1-2000 recomendado): ").strip()
        try:
            lim = int(raw)
            if lim <= 0:
                raise ValueError
            break
        except ValueError:
            print("Por favor ingrese un número entero positivo.")
    return dep, lim

def preparar_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df

    cols = list(df.columns)
    selected = {}
    for header, candidates in CANDIDATES.items():
        found = pick_first_existing(candidates, cols)
        selected[header] = found
    real_cols = {h: c for h, c in selected.items() if c is not None}
    if not real_cols:
        return pd.DataFrame(columns=HEADERS)

    sdf = df[list(real_cols.values())].copy()
    sdf.columns = list(real_cols.keys())

    for h in HEADERS:
        if h not in sdf.columns:
            sdf[h] = ""
    sdf = sdf[HEADERS]
    return sdf

def imprimir_tabla(sdf: pd.DataFrame, max_width: int = 30):
    rows: List[Dict[str, str]] = sdf.fillna("").astype(str).to_dict(orient="records")
    widths = compute_column_widths(rows, HEADERS, max_width=max_width)
    aligns = ["<", "<", ">", "<", "<", "<"]

    print(format_row(HEADERS, widths, aligns))
    print("-" * (sum(widths) + 3 * (len(widths) - 1)))

    for r in rows:
        vals = [r.get(h, "") for h in HEADERS]
        print(format_row(vals, widths, aligns))