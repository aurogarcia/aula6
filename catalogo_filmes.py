from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
filmes_col = client["cinema"]["filmes"]
filmes_col.insert_many([
    {"titulo": "Inception",    "ano": 2010, "nota": 8.8,
     "generos": ["Ficção","Thriller"], "diretor": "Nolan"},
    {"titulo": "Parasite",     "ano": 2019, "nota": 8.6,
     "generos": ["Drama","Suspense"],  "diretor": "Bong"},
    {"titulo": "Interstellar", "ano": 2014, "nota": 8.6,
     "generos": ["Ficção","Drama"],    "diretor": "Nolan"},
    {"titulo": "The Godfather","ano": 1972, "nota": 9.2,
     "generos": ["Crime","Drama"],     "diretor": "Coppola"},
    {"titulo": "1917",         "ano": 2019, "nota": 8.3,
     "generos": ["Guerra","Drama"],    "diretor": "Mendes"},
])

bons = filmes_col.find({"nota": {"$gt": 8.5}},
                        {"titulo": 1, "nota": 1, "_id": 0})
print("Filmes bem avaliados:")
for f in bons:
    print(f" {f['titulo']} — {f['nota']}")

nolan = list(filmes_col.find({"diretor": "Nolan"},
                              {"titulo": 1, "ano": 1, "_id": 0}))
print(f"\nFilmes de Nolan ({len(nolan)} encontrados):")
for f in nolan:
    print(f"  {f['titulo']} ({f['ano']})")

filmes_col.update_one(
    {"titulo": "Parasite"},
    {"$set": {"nota": 8.7, "oscar": True}}
)

total_drama = filmes_col.count_documents(
    {"generos": "Drama"}
)
print(f"\nFilmes com gênero Drama: {total_drama}")

print("\nFilmes ordenados por nota (decrescente):")
filmes_ordenados = filmes_col.find({}, {"titulo": 1, "nota": 1, "_id": 0}).sort("nota", -1)
for filme in filmes_ordenados:
    print(f" {filme['titulo']} — {filme['nota']}")

print("\nFilmes lançados após 2015:")
filmes_recentes = filmes_col.find({"ano": {"$gt": 2015}}, {"titulo": 1, "ano": 1, "_id": 0})
for filme in filmes_recentes:
    print(f" {filme['titulo']} ({filme['ano']})")

resultado_assistido = filmes_col.update_many({}, {"$set": {"assistido": False}})
print(f"\nCampo 'assistido' adicionado em {resultado_assistido.modified_count} filmes")

filme_menor_nota = filmes_col.find({}, {"titulo": 1, "nota": 1, "_id": 0}).sort("nota", 1).limit(1)
filme_para_deletar = list(filme_menor_nota)[0]
print(f"\nFilme com menor nota: {filme_para_deletar['titulo']} (Nota: {filme_para_deletar['nota']})")
resultado_delete = filmes_col.delete_one({"titulo": filme_para_deletar['titulo']})
print(f"Filme deletado! Documentos removidos: {resultado_delete.deleted_count}")