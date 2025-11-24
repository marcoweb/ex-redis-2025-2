import redis
import json

db = redis.Redis(
    host = "localhost",
    port = 6379,
    db = 0,
    decode_responses = True
)

def adicionar_tarefa(descricao:str):
    tarefa_id = db.incr("next_id")

    tarefa = {
        "id" : tarefa_id,
        "descricao" : descricao,
        "concluida" : False
    }

    db.hset("tarefas_plus", tarefa_id, json.dumps(tarefa))
    print(f"Tarefa Adicionada (ID: {tarefa_id})")

def listar_tarefas():
    tarefas = db.hgetall("tarefas_plus")
    if not tarefas:
        print("Nenhuma Tarefa Cadastrada")
        return
    
    print("\n----LISTA DE TAREFAS----")
    for id, dados in tarefas.items():
        tarefa = json.loads(dados)
        status = "Concluída" if tarefa["concluida"] else "Pendente"
        print(f"{tarefa["id"]} : {tarefa["descricao"]} - {status}")
    print("\n------------------------")

def concluir_tarefa(tarefa_id):
    dados = db.hget("tarefas_plus", tarefa_id)

    if not dados:
        print("Tarefa Não encontrada")
        return

    tarefa = json.loads(dados)
    tarefa["concluida"] = True

    db.hset("tarefas_plus", tarefa_id, json.dumps(tarefa))
    print(f"Tarefa {tarefa_id} marcada como concluída.")

def remover_tarefa(tarefa_id):
    if db.hdel("tarefas_plus", tarefa_id):
        print(f"Tarefa {tarefa_id} removida.")
    else:
        print("Tarefa não encontrada.")

def listar_pendentes():
    tarefas = db.hgetall("tarefas_plus")

    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    print("\n--- TAREFAS PENDENTES ---")
    for id, dados in tarefas.items():
        tarefa = json.loads(dados)
        if not tarefa["concluida"]:
            print(f"{tarefa["id"]} : {tarefa["descricao"]}")
    print("\n-------------------------")
    

def menu():
    while True:
        print("1 - Adicionar Tarefa")
        print("2 - Listar Tarefas")
        print("3 - Marcar Tarefa Concluída")
        print("4 - Remover Tarefa")
        print("5 - Listar Tarefas Pendentes")
        print("0 - Sair")
    
        opcao = input("Escolha uma opção (1-2): ")

        if opcao == "1":
            tarefa = input("Digite uma tarefa: ")
            adicionar_tarefa(tarefa)
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            listar_tarefas()
            tarefa_id = input("ID da Tarefa: ")
            concluir_tarefa(tarefa_id)
        elif opcao == "4":
            listar_tarefas()
            tarefa_id = input("ID da Tarefa: ")
            remover_tarefa(tarefa_id)
        elif opcao == "5":
            listar_pendentes()
        elif opcao == "0":
            break

menu()