# tarefas.py
from datetime import datetime

def cadastrar_tarefa(lista_tarefas, descricao, data_vencimento, status="pendente"):
    tarefa = {
        "descricao": descricao,
        "data_vencimento": data_vencimento,
        "status": status
    }
    lista_tarefas.append(tarefa)
    print("Tarefa cadastrada com sucesso!")


def listar_tarefas(lista_tarefas, filtro_status=None):
    print("\nLISTA DE TAREFAS:")
    for i, tarefa in enumerate(lista_tarefas):
        if filtro_status and tarefa["status"] != filtro_status:
            continue
        print(f"{i+1}. {tarefa['descricao']} - {tarefa['data_vencimento']} - {tarefa['status']}")
    if not lista_tarefas:
        print("Nenhuma tarefa cadastrada.")


def atualizar_tarefa(lista_tarefas, indice, nova_descricao=None, nova_data=None, novo_status=None):
    if 0 <= indice < len(lista_tarefas):
        if nova_descricao:
            lista_tarefas[indice]["descricao"] = nova_descricao
        if nova_data:
            lista_tarefas[indice]["data_vencimento"] = nova_data
        if novo_status:
            lista_tarefas[indice]["status"] = novo_status
        print("Tarefa atualizada com sucesso!")
    else:
        print("Índice inválido.")


def remover_tarefa(lista_tarefas, indice):
    if 0 <= indice < len(lista_tarefas):
        lista_tarefas.pop(indice)
        print("Tarefa removida com sucesso!")
    else:
        print("Índice inválido.")
