from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["aula_ds"]

print(f"Conectado ao banco! Total de alunos: {db['alunos'].count_documents({})}")

print("Todos os alunos:")
for doc in db["alunos"].find():
    print(f"  {doc['nome']} - Período {doc['periodo']}")

print("Alunos do período 3:")
for doc in db["alunos"].find({"periodo": 3}):
    print(f"  {doc['nome']}")

print("Alunos de Engenharia:")
engenharia = list(db["alunos"].find({"curso": "Engenharia"}))
medias_eng = [a['media'] for a in engenharia if 'media' in a]
if medias_eng:
    print(f"  Total: {len(engenharia)} alunos | Média do curso: {sum(medias_eng)/len(medias_eng):.1f}")
for doc in engenharia:
    print(f"  {doc['nome']} - Média: {doc.get('media', 'N/A')}")

print("Nome e média apenas:")
for doc in db["alunos"].find({}, {"nome": 1, "media": 1, "_id": 0}):
    if "media" in doc:
        print(f"  {doc['nome']}: {doc['media']}")
    else:
        print(f"  {doc['nome']}: sem média")

print("Alunos com média > 8.0:")
for doc in db["alunos"].find({"media": {"$gt": 8.0}}):
    print(f"  {doc['nome']}: {doc['media']}")

print(f"Total de alunos no sistema: {db['alunos'].count_documents({})}")
print(f"Alunos ativos: {db['alunos'].count_documents({'ativo': True})}")

print("Catálogo final de alunos:")
for doc in db["alunos"].find().sort("nome", 1):
    media = doc.get('media', 'N/A')
    curso = doc.get('curso', 'N/A')
    print(f"  {doc['nome']} | {curso} | Período {doc['periodo']} | Média: {media}")