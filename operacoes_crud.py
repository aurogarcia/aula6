from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["aula_ds"]
alunos = db["alunos"]

resultado = alunos.insert_one({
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
alunos.insert_many(varios)

# ---- READ ----

# Buscar todos
for doc in alunos.find():
    print(doc)

# Buscar com filtro
alunos_p3 = alunos.find({"periodo": 3})
for doc in alunos_p3:
    print(doc["nome"])

alunos.find({}, {"nome": 1, "media": 1, "_id": 0})

alunos.find({"media": {"$gt": 8.0}})

alunos.update_one(
    {"nome": "Carlos Lima"},
    {"$set": {"media": 7.5}}
)

alunos.update_many(
    {"periodo": 2},
    {"$inc": {"periodo": 1}}
)

alunos.update_many(
    {},
    {"$set": {"turma": "2026-1"}}
)

alunos.delete_one({"nome": "Pedro Nunes"})

alunos.delete_many({"ativo": False})

print("Total de alunos:", alunos.count_documents({}))
print("Alunos ativos:",   alunos.count_documents({"ativo": True}))
print("Coleções:", client["aula_ds"].list_collection_names())