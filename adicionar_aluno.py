from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["aula_ds"]

novo_aluno = {
    "nome": "João Santos",
    "curso": "Arquitetura", 
    "periodo": 4,
    "media": 8.7,
    "ativo": True,
    "semestre": "2026-1"
}

resultado = db["alunos"].insert_one(novo_aluno)
print(f"Aluno adicionado! ID: {resultado.inserted_id}")

novos_alunos = [
    {"nome": "Fernanda Costa", "periodo": 2, "media": 9.1, "curso": "Biomedicina"},
    {"nome": "Ricardo Alves", "periodo": 3, "media": 7.4, "curso": "Economia"},
]

resultado = db["alunos"].insert_many(novos_alunos)
print(f"{len(resultado.inserted_ids)} alunos adicionados!")

total = db["alunos"].count_documents({})
print(f"Total de alunos no sistema: {total}")

print("Últimos alunos:")
ultimos = db["alunos"].find().sort("_id", -1).limit(3)
for aluno in ultimos:
    print(f"  {aluno['nome']} - {aluno.get('curso', 'N/A')}")