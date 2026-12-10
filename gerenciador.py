<<<<<<< HEAD
import json
import os
from time import sleep


Arquivo = "tarefas.json"

def carregar_tarefas():
    if not os.path.exists(Arquivo):
        return []
    try:
        with open(Arquivo, "r", encoding="utf-8") as f:
            return json.load(f).get("tarefas", [])
    except json.JSONDecodeError:
       return []

def salvar_tarefas(tarefas):
    with open(Arquivo, "w", encoding="utf-8") as f:
        json.dump({"tarefas": tarefas}, f, ensure_ascii=False, indent=4)

tarefas = carregar_tarefas()
while True:
    print("\nEscolha uma opção:")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Remover tarefa")
    print("4. atualizar tarefa")
    print("5. marcar tarefa como concluída")
    print("6. Sair")
    opcao = input("Digite o número da opção desejada: ")
    if opcao == "1":
        tarefa = input("Digite a descrição da tarefa: ")
        tarefas.append(tarefa)
        salvar_tarefas(tarefas)
        print("loading", end="", flush=True)
        for i in range(3):
            print(".", end="", flush=True)
            sleep(1)
        print(f"Tarefa '{tarefa}' adicionada com sucesso!")
    elif opcao == "2":
        print("Listando todas as tarefas", end="", flush=True)
        for i in range(3):
                    print(".", end="", flush=True)
                    sleep(1)
        for i, tarefa in enumerate(tarefas):
            print(f"{i + 1}. {tarefa}")
    elif opcao == "3":
        tarefa_id = input("Digite o ID da tarefa que deseja remover: ")
        if 1 <= int(tarefa_id) <= len(tarefas):
            tarefa_removida = tarefas.pop(int(tarefa_id) - 1)
            salvar_tarefas(tarefas)
            print("loading", end="", flush=True)
            for i in range(3):
                print(".", end="", flush=True)
                sleep(1)
            print(f"Tarefa '{tarefa_removida}' removida com sucesso!")
        else:
            print("ID inválido. Por favor, tente novamente.")
    elif opcao == "4":
        tarefa_id = input("Digite o ID da tarefa que deseja atualizar: ")
        if 1 <= int(tarefa_id) <= len(tarefas):
            nova_descrição = input("Digite a nova descrição da tarefa:")
            tarefas[int(tarefa_id) - 1] = nova_descrição
            salvar_tarefas(tarefas)
        else:
            print("ID inválido. Por favor, tente novamente.")
    elif opcao == "5":
        tarefa_id = input("Digite o ID da tarefa que deseja marcar como concluída:")
        tarefa_id = int(tarefa_id) 
        if 1 <= tarefa_id <= len(tarefas):
            tarefas[tarefa_id - 1] = f"{tarefas[tarefa_id - 1]} (Concluída)"
            salvar_tarefas(tarefas)
            print("loading", end="", flush=True)
            for i in range(3):
             print(".", end="", flush=True)
             sleep(1)
            print(f"Tarefa '{tarefas[tarefa_id - 1]}' marcada como concluída!")    
    elif opcao == "6":
        print("Saindo do programa...")
        break   
    else: 
        print("Opção inválida. Por favor, tente novamente.")
=======
import json
import os
from time import sleep


Arquivo = "tarefas.json"

def carregar_tarefas():
    if not os.path.exists(Arquivo):
        return []
    try:
        with open(Arquivo, "r", encoding="utf-8") as f:
            return json.load(f).get("tarefas", [])
    except json.JSONDecodeError:
       return []

def salvar_tarefas(tarefas):
    with open(Arquivo, "w", encoding="utf-8") as f:
        json.dump({"tarefas": tarefas}, f, ensure_ascii=False, indent=4)

tarefas = carregar_tarefas()
while True:
    print("\nEscolha uma opção:")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Remover tarefa")
    print("4. atualizar tarefa")
    print("5. marcar tarefa como concluída")
    print("6. Sair")
    opcao = input("Digite o número da opção desejada: ")
    if opcao == "1":
        tarefa = input("Digite a descrição da tarefa: ")
        tarefas.append(tarefa)
        salvar_tarefas(tarefas)
        print("loading", end="", flush=True)
        for i in range(3):
            print(".", end="", flush=True)
            sleep(1)
        print(f"Tarefa '{tarefa}' adicionada com sucesso!")
    elif opcao == "2":
        print("Listando todas as tarefas", end="", flush=True)
        for i in range(3):
                    print(".", end="", flush=True)
                    sleep(1)
        for i, tarefa in enumerate(tarefas):
            print(f"{i + 1}. {tarefa}")
    elif opcao == "3":
        tarefa_id = input("Digite o ID da tarefa que deseja remover: ")
        if 1 <= int(tarefa_id) <= len(tarefas):
            tarefa_removida = tarefas.pop(int(tarefa_id) - 1)
            salvar_tarefas(tarefas)
            print("loading", end="", flush=True)
            for i in range(3):
                print(".", end="", flush=True)
                sleep(1)
            print(f"Tarefa '{tarefa_removida}' removida com sucesso!")
        else:
            print("ID inválido. Por favor, tente novamente.")
    elif opcao == "4":
        tarefa_id = input("Digite o ID da tarefa que deseja atualizar: ")
        if 1 <= int(tarefa_id) <= len(tarefas):
            nova_descrição = input("Digite a nova descrição da tarefa:")
            tarefas[int(tarefa_id) - 1] = nova_descrição
            salvar_tarefas(tarefas)
        else:
            print("ID inválido. Por favor, tente novamente.")
    elif opcao == "5":
        tarefa_id = input("Digite o ID da tarefa que deseja marcar como concluída:")
        tarefa_id = int(tarefa_id) 
        if 1 <= tarefa_id <= len(tarefas):
            tarefas[tarefa_id - 1] = f"{tarefas[tarefa_id - 1]} (Concluída)"
            salvar_tarefas(tarefas)
            print("loading", end="", flush=True)
            for i in range(3):
                print(".", end="", flush=True)
                sleep(1)
            print(f"Tarefa '{tarefas[tarefa_id - 1]}' marcada como concluída!")    
    elif opcao == "6":
        print("Saindo do programa...")
        break   
    else: 
        print("Opção inválida. Por favor, tente novamente.")
>>>>>>> 9a6ba1b ( tempo de carregamento adicionado)
        