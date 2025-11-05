from pymongo import MongoClient

cliente = MongoClient("mongodb://localhost:27017")
db = cliente["FATEC"]
collectoin = db["NBA"]



def search_mongodb(field,value):
    query = {field:{"$regex":value,"$options":"i"}}
    results = collectoin.find(query)
    return list(results)



def update_mongodb(field, old_value, new_value):
    query ={field:{"$regex":old_value,"$options":"i"}}
    update ={"$set":{field:new_value}}
    result = collectoin.update_many(query,update)
    return result.modified_count



def delete_mongodb(fild,value):
    query ={fild:{"$regex":value,"$options":"i"}}
    resut = collectoin.delete_many(query)
    return resut.deleted_count


print("Pesquse no Mongo1")
field = input("Digite o nome do campo na pesquisa: ")
value = input("Digite o valor do campo na pesquisa: ")

resultado = search_mongodb(field,value)

print("resultado da pesquisa")

for doc in resultado:
    print(doc)

if resultado:
    acao = input("quer (a) atuazilar ou (e) excuir")
    if acao.lower() =="a":
        novo_valor = input(f"Digite o novo valor para {field}")
        mod_count =update_mongodb(field,value,novo_valor)
        print(f"{mod_count} documet's atualizado's")
        resultado_atualizadp = search_mongodb(field,novo_valor)
        print("Resultado após a atualização")
            
        for doc in resultado_atualizadp:
            print(doc)
        else:
            print("Nenhum documento encontrado para a pesquisa realizada")
    elif acao.lower() =="e":
        del_count = delete_mongodb(field,value)
        print("Excluido com sucesso")
        resultado_atualizadp = search_mongodb(field,value)
        print("Resultado após a deletar")
        for doc in resultado_atualizadp:
            print(doc)
        else:
            print("Nenhum documento encontrado para a pesquisa realizada")





        
