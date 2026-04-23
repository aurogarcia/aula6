from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["aula_ds"]

db["alunos"].delete_many({})
print("Coleção limpa!")

resultado = db["alunos"].insert_one({
    "nome": "Ana Souza",
    "curso": "Ciência de Dados",
    "periodo": 3,
    "notas": [8.5, 9.2, 7.8],
    "ativo": True
})
print("ID inserido:", resultado.inserted_id)

varios = [
    {"nome": "Carlos Lima",  "periodo": 2, "media": 7.1},
    {"nome": "Julia Mendes", "periodo": 3, "media": 9.4},
    {"nome": "Pedro Nunes",  "periodo": 2, "media": 6.8},
]
db["alunos"].insert_many(varios)

for doc in db["alunos"].find():
    print(doc)

alunos_p3 = db["alunos"].find({"periodo": 3})
for doc in alunos_p3:
    print(doc["nome"])

for doc in db["alunos"].find({}, {"nome": 1, "media": 1, "_id": 0}):
    print(doc)

for doc in db["alunos"].find({"media": {"$gt": 8.0}}):
    print(f"{doc['nome']}: {doc['media']}")

for doc in db["alunos"].find({"media": {"$gte": 7, "$lte": 9}}):
    print(f"{doc['nome']}: {doc['media']}")

for doc in db["alunos"].find({"media": {"$gte": 6, "$lte": 10}}):
    print(f"{doc['nome']}: {doc['media']}")

for doc in db["alunos"].find({"periodo": {"$in": [2, 3]}}):
    print(f"{doc['nome']}: período {doc['periodo']}")

for doc in db["alunos"].find({"nome": {"$regex": "^J"}}):
    print(doc['nome'])

result = db["alunos"].update_one(
    {"nome": "Carlos Lima"},          
    {"$set": {"media": 7.5}}          
)
print(f"Documentos atualizados: {result.modified_count}")

result = db["alunos"].update_many(
    {"periodo": 2},
    {"$inc": {"periodo": 1}} 
)
print(f"Períodos incrementados: {result.modified_count} alunos")

result = db["alunos"].update_many(
    {},
    {"$set": {"turma": "2026-1"}}
)
print(f"Campo 'turma' adicionado a {result.modified_count} alunos")

for doc in db["alunos"].find():
    print(f"{doc['nome']}: período {doc['periodo']}, turma {doc.get('turma', 'N/A')}")

result = db["alunos"].delete_one({"nome": "Pedro Nunes"})
print(f"Pedro Nunes removido: {result.deleted_count} documento(s)")

result = db["alunos"].delete_many({"ativo": False})
print(f"Alunos inativos removidos: {result.deleted_count}")

print("Total de alunos:", db["alunos"].count_documents({}))
print("Alunos ativos:",   db["alunos"].count_documents({"ativo": True}))
print("Coleções:", client["aula_ds"].list_collection_names())