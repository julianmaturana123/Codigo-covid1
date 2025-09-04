from typing import Dict, Any, List
import os
import pandas as pd
from sodapy import Socrata

DOMAIN = "www.datos.gov.co"
DATASET_ID = "gt2j-8ykr"

def get_client() -> Socrata:
    app_token = os.getenv("DATOS_GOV_CO_APP_TOKEN", None)
    return Socrata(DOMAIN, app_token, timeout=60)

def fetch_cases(departamento: str, limite: int) -> pd.DataFrame:
    client = get_client()
    where_clause = f"departamento_nom = '{departamento}'"

    results: List[Dict[str, Any]] = client.get(
        DATASET_ID,
        where=where_clause,
        limit=limite
    )

    df = pd.DataFrame.from_records(results)
    return df