from pymongo import MongoClient

cliente = MongoClient("mongodb://localhost:27017")
db = cliente["FATEC"]
collectoin = db["NBA"]

print("tudo ok")

def search_mongodb(field,value):
    query = {field:{"$regex":value,"$options":"i"}}
    results = collectoin.find(query)
    return list(results)

print("Pesquse no Mongo1")
field = input("Digite o nome do campo na pesquisa: ")
value = input("Digite o valor do campo na pesquisa: ")

resultado = search_mongodb(field,value)

print("resultado da pesquisa")

for doc in resultado:
    print(doc)