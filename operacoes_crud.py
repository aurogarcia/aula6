from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
alunos = client["aula_ds"]["alunos"]

print("Estado inicial:")
print(f"Total de alunos: {alunos.count_documents({})}")

result1 = alunos.update_one(
    {"nome": "Carlos Lima"},
    {"$set": {"media": 7.5}}
)
print(f"Carlos Lima - média atualizada: {result1.modified_count} documento(s)")

result2 = alunos.update_many(
    {"periodo": 2},
    {"$inc": {"periodo": 1}}
)
print(f"Períodos incrementados: {result2.modified_count} aluno(s)")

result3 = alunos.update_many(
    {},
    {"$set": {"turma": "2026-1"}}
)
print(f"Campo turma adicionado: {result3.modified_count} aluno(s)")

result4 = alunos.delete_one({"nome": "Pedro Nunes"})
print(f"Pedro Nunes removido: {result4.deleted_count} documento(s)")

result5 = alunos.delete_many({"ativo": False})
print(f"Alunos inativos removidos: {result5.deleted_count} documento(s)")

print("Total de alunos:", alunos.count_documents({}))
print("Alunos ativos:",   alunos.count_documents({"ativo": True}))
print("Coleções:", client["aula_ds"].list_collection_names())

print("Alunos no sistema:")
for aluno in alunos.find().sort("nome", 1):
    nome = aluno["nome"]
    periodo = aluno.get("periodo", "N/A")
    media = aluno.get("media", "N/A")
    turma = aluno.get("turma", "N/A")
    print(f"  {nome} | {periodo}º período | Média: {media} | Turma: {turma}")