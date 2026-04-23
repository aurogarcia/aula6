from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

print("VISUALIZADOR DO BANCO DE DADOS")

bases = client.list_database_names()
for base in bases:
    if base not in ['admin', 'config', 'local']:
        print(f"Base: {base}")

print("BASE: aula_ds")
db_alunos = client["aula_ds"]

if "alunos" in db_alunos.list_collection_names():
    total_alunos = db_alunos["alunos"].count_documents({})
    print(f"Total de alunos: {total_alunos}")
    
    print("LISTA DE ALUNOS:")
    for i, aluno in enumerate(db_alunos["alunos"].find().sort("nome", 1), 1):
        nome = aluno["nome"]
        curso = aluno.get("curso", "N/A")
        periodo = aluno.get("periodo", "N/A")
        media = aluno.get("media", "N/A")
        print(f"  {i:2d}. {nome:<15} | {curso:<12} | {periodo}º período | Média: {media}")

print("BASE: cinema")
db_filmes = client["cinema"]

if "filmes" in db_filmes.list_collection_names():
    total_filmes = db_filmes["filmes"].count_documents({})
    print(f"Total de filmes: {total_filmes}")
    
    print("LISTA DE FILMES:")
    for i, filme in enumerate(db_filmes["filmes"].find().sort("nota", -1), 1):
        titulo = filme["titulo"]
        ano = filme.get("ano", "N/A")
        nota = filme.get("nota", "N/A")
        diretor = filme.get("diretor", "N/A")
        print(f"  {i:2d}. {titulo:<15} | {ano} | {nota} | Dir: {diretor}")

print("Use MongoDB Compass para interface gráfica!")
print("Conecte em: mongodb://localhost:27017")