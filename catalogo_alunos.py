
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["aula_ds"]

db["alunos"].delete_many({})
print("Coleção de alunos limpa!")

resultado = db["alunos"].insert_one({
    "nome": "Ana Souza",
    "curso": "Ciência de Dados",
    "periodo": 3,
    "notas": [8.5, 9.2, 7.8],
    "ativo": True
})
print(f"Ana Souza inserida! ID: {resultado.inserted_id}")

varios_alunos = [
    {"nome": "Carlos Lima",  "periodo": 2, "media": 7.1, "curso": "Engenharia"},
    {"nome": "Julia Mendes", "periodo": 3, "media": 9.4, "curso": "Medicina"},
    {"nome": "Pedro Nunes",  "periodo": 2, "media": 6.8, "curso": "Direito"},
    {"nome": "Maria Silva",  "periodo": 1, "media": 8.2, "curso": "Psicologia"},
]
db["alunos"].insert_many(varios_alunos)

print(f"{db['alunos'].count_documents({})} alunos inseridos!")

print("Todos os alunos:")
for doc in db["alunos"].find():
    print(f"  {doc['nome']} - Período {doc['periodo']}")

print("Alunos do período 3:")
for doc in db["alunos"].find({"periodo": 3}):
    print(f"  {doc['nome']}")

print("Nome e média apenas:")
for doc in db["alunos"].find({}, {"nome": 1, "media": 1, "_id": 0}):
    if "media" in doc:
        print(f"  {doc['nome']}: {doc['media']}")
    else:
        print(f"  {doc['nome']}: sem média")

print("Alunos com média > 8.0:")
for doc in db["alunos"].find({"media": {"$gt": 8.0}}):
    print(f"  {doc['nome']}: {doc['media']}")

result = db["alunos"].update_one(
    {"nome": "Carlos Lima"},
    {"$set": {"media": 7.8, "status": "Aprovado"}}
)
print(f"Carlos Lima atualizado! Documentos modificados: {result.modified_count}")

result = db["alunos"].update_many(
    {},
    {"$set": {"semestre": "2026-1", "ativo": True}}
)
print(f"Campo 'semestre' adicionado a {result.modified_count} alunos")

print(f"Total de alunos no sistema: {db['alunos'].count_documents({})}")
print(f"Alunos ativos: {db['alunos'].count_documents({'ativo': True})}")

print("Catálogo final de alunos:")
for doc in db["alunos"].find().sort("nome", 1):
    media = doc.get('media', 'N/A')
    curso = doc.get('curso', 'N/A')
    print(f"  {doc['nome']} | {curso} | Período {doc['periodo']} | Média: {media}")