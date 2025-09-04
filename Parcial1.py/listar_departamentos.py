from api_client import get_client, DATASET_ID
import pandas as pd

client = get_client()
results = client.get(DATASET_ID, select="distinct departamento_nom", limit=100)
df = pd.DataFrame.from_records(results)
print("Departamentos disponibles en el dataset:")
print(df)
