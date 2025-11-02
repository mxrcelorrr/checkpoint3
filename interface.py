# interface.py
from tarefas import cadastrar_tarefa, listar_tarefas, atualizar_tarefa, remover_tarefa
from persistencia import salvar_tarefas, carregar_tarefas

def menu():
    tarefas = carregar_tarefas()

    while True:
        print("\n=== GERENCIADOR DE TAREFAS ===")
        print("1. Cadastrar tarefa")
        print("2. Listar tarefas")
        print("3. Atualizar tarefa")
        print("4. Remover tarefa")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            descricao = input("Descrição: ")
            data = input("Data de vencimento (dd/mm/aaaa): ")
            cadastrar_tarefa(tarefas, descricao, data)
        elif opcao == "2":
            filtro = input("Filtrar por status (pendente/andamento/concluída): ")
            listar_tarefas(tarefas, filtro if filtro else None)
        elif opcao == "3":
            listar_tarefas(tarefas)
            indice = int(input("Número da tarefa para atualizar: ")) - 1
            nova_desc = input("Nova descrição: ") or None
            nova_data = input("Nova data: ") or None
            novo_status = input("Novo status (pendente/andamento/concluída): ") or None
            atualizar_tarefa(tarefas, indice, nova_desc, nova_data, novo_status)
        elif opcao == "4":
            listar_tarefas(tarefas)
            indice = int(input("Número da tarefa para remover: ")) - 1
            remover_tarefa(tarefas, indice)
        elif opcao == "5":
            salvar_tarefas(tarefas)
            print("Saindo do sistema")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()