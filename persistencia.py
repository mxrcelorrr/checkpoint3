import json

def salvar_tarefas(lista_tarefas, arquivo="tarefas.json"):
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(lista_tarefas, f, ensure_ascii=False, indent=4)
    print("Tarefas salvas com sucesso!")


def carregar_tarefas(arquivo="tarefas.json"):
    try:
        with open(arquivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
