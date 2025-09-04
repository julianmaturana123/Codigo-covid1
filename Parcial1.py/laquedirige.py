from api_client import fetch_cases
from ui import pedir_parametros, preparar_dataframe, imprimir_tabla

def main():
    print("Consulta COVID-19 Colombia (gt2j-8ykr)")
    departamento, limite = pedir_parametros()
    df = fetch_cases(departamento, limite)

    if df.empty:
        print("No se obtuvieron resultados. Verifique el nombre del departamento e intente de nuevo.")
        return

    sdf = preparar_dataframe(df)

    if sdf.empty or len(sdf) == 0:
        print("No fue posible mapear las columnas esperadas en la respuesta del API.")
        return

    imprimir_tabla(sdf)

if __name__ == "__main__":
    main()
