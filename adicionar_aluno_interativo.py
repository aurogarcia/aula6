from pymongo import MongoClient

def conectar_bd():
    client = MongoClient("mongodb://localhost:27017/")
    return client["aula_ds"]["alunos"]

def adicionar_aluno_interativo():
    alunos_col = conectar_bd()
    
    print("ADICIONAR NOVO ALUNO")
    nome = input("Nome do aluno: ")
    curso = input("Curso: ")
    periodo = int(input("Período: "))
    media = float(input("Média: "))
    ativo = input("Ativo (s/n): ").lower() == 's'
    semestre = input("Semestre (ex: 2026-1): ")
    
    novo_aluno = {
        "nome": nome,
        "curso": curso,
        "periodo": periodo,
        "media": media,
        "ativo": ativo,
        "semestre": semestre
    }
    
    
    resultado = alunos_col.insert_one(novo_aluno)
    print(f"Aluno '{nome}' adicionado com sucesso!")
    print(f"ID: {resultado.inserted_id}")
    
    total = alunos_col.count_documents({})
    print(f"Total de alunos no sistema: {total}")

if __name__ == "__main__":
    adicionar_aluno_interativo()