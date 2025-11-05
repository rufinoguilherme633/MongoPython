import pandas as pd;
from pymongo import MongoClient



cliente = MongoClient("mongodb://localhost:27017/")

db = cliente["FATEC"]

collection = db["metrosp_stations"]




try:
    csv_file = "metrosp_stations.csv"
    data = pd.read_csv(csv_file)

    data_disc = data.to_dict("records")

    collection.insert_many(data_disc)
    print("tudo ok, conectado co sucessp")
except Exception as e:
    print(f"erro {e}")
