import os, databento as db
from dotenv import load_dotenv
load_dotenv()
client = db.Historical(os.environ["DATABENTO_API_KEY"])
for schema in ["statistics", "definition", "ohlcv-1d"]:
    cost = client.metadata.get_cost(
        dataset="GLBX.MDP3", symbols=["CL.FUT"], stype_in="parent",
        schema=schema, start="2010-06-06", end="2026-12-08",
    )
    print(schema, cost)