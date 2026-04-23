

from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
filmes_col = client["cinema"]["filmes"]

filmes_col.delete_many({})
print("Coleção de filmes limpa!")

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

print(f"{filmes_col.count_documents({})} filmes inseridos!")

bons = filmes_col.find({"nota": {"$gt": 8.5}},
                        {"titulo": 1, "nota": 1, "_id": 0})
print("Filmes bem avaliados:")
for f in bons:
    print(f" {f['titulo']} — {f['nota']}")

nolan = list(filmes_col.find({"diretor": "Nolan"},
                              {"titulo": 1, "ano": 1, "_id": 0}))
print(f"Filmes de Nolan ({len(nolan)} encontrados):")
for f in nolan:
    print(f"  {f['titulo']} ({f['ano']})")

resultado = filmes_col.update_one(
    {"titulo": "Parasite"},
    {"$set": {"nota": 8.7, "oscar": True}}
)
print(f"Parasite atualizado! Documentos modificados: {resultado.modified_count}")

total_drama = filmes_col.count_documents(
    {"generos": "Drama"}
)
print(f"Filmes com gênero Drama: {total_drama}")

print(f"Total de filmes no catálogo: {filmes_col.count_documents({})}")
print(f"Bases de dados: {client.list_database_names()}")

print("Filmes ordenados por nota (decrescente):")
filmes_ordenados = filmes_col.find({}, {"titulo": 1, "nota": 1, "_id": 0}).sort("nota", -1)
for i, filme in enumerate(filmes_ordenados, 1):
    print(f"  {i}º. {filme['titulo']} — {filme['nota']}")

print("Filmes lançados após 2015:")
recentes = filmes_col.find({"ano": {"$gt": 2015}}, {"titulo": 1, "ano": 1, "_id": 0})
for filme in recentes:
    print(f"  {filme['titulo']} ({filme['ano']})")

resultado = filmes_col.update_many(
    {},
    {"$set": {"assistido": False}}
)
print(f"Campo 'assistido: False' adicionado a {resultado.modified_count} filmes")

menor_nota = filmes_col.find().sort("nota", 1).limit(1)
filme_menor = list(menor_nota)[0]
print(f"Filme com menor nota: {filme_menor['titulo']} ({filme_menor['nota']})")

resultado = filmes_col.delete_one({"_id": filme_menor["_id"]})
print(f"Filme '{filme_menor['titulo']}' removido! Documentos deletados: {resultado.deleted_count}")

print(f"Total de filmes restantes: {filmes_col.count_documents({})}")
print(f"Filmes assistidos: {filmes_col.count_documents({'assistido': True})}")
print(f"Filmes não assistidos: {filmes_col.count_documents({'assistido': False})}")

print("Catálogo final:")
for filme in filmes_col.find({}, {"titulo": 1, "nota": 1, "assistido": 1, "_id": 0}).sort("nota", -1):
    status = "✓" if filme.get('assistido', False) else "○"
    print(f"  {status} {filme['titulo']} — {filme['nota']}")