regras = [
    # Vegetarianos
    {"condicoes": {"vegetariano": "sim", "leve": "sim"},
     "conclusao": "Sugestão: Salada de grão-de-bico com legumes frescos."},

    {"condicoes": {"vegetariano": "sim", "leve": "nao", "massa": "sim"},
     "conclusao": "Sugestão: Lasanha de berinjela com queijo."},

    {"condicoes": {"vegetariano": "sim", "leve": "nao", "massa": "nao"},
     "conclusao": "Sugestão: Risoto de cogumelos."},

    # Não vegetarianos
    {"condicoes": {"vegetariano": "nao", "leve": "sim", "massa": "sim"},
     "conclusao": "Sugestão: Macarrão integral com frango desfiado e legumes."},

    {"condicoes": {"vegetariano": "nao", "leve": "sim", "massa": "nao"},
     "conclusao": "Sugestão: Filé de frango grelhado com salada."},

    {"condicoes": {"vegetariano": "nao", "leve": "nao", "massa": "sim"},
     "conclusao": "Sugestão: Espaguete à bolonhesa."},

    {"condicoes": {"vegetariano": "nao", "leve": "nao", "massa": "nao"},
     "conclusao": "Sugestão: Churrasco com acompanhamentos."},

    # Outras
    {"condicoes": {"vegetariano": "sim", "leve": "sim", "massa": "sim"},
     "conclusao": "Sugestão: Penne ao pesto com tomate seco."},

    {"condicoes": {"vegetariano": "nao", "leve": "sim"},
     "conclusao": "Sugestão: Peixe assado com legumes."},

    {"condicoes": {"vegetariano": "nao", "leve": "nao"},
     "conclusao": "Sugestão: Feijoada completa."}
]

def planejar_refeicao(fatos):
    for regra in regras:
        if all(fatos.get(cond) == valor for cond, valor in regra["condicoes"].items()):
            return regra["conclusao"]
    return "Nenhuma sugestão encontrada com as condições dadas."

def sistema_especialista():
    print("=== Sistema Especialista de Refeições ===")
    print("Responda com 'sim' ou 'nao'\n")

    fatos = {}
    fatos["vegetariano"] = input("Você é vegetariano? ").strip().lower()
    fatos["leve"] = input("Prefere uma refeição leve? ").strip().lower()
    fatos["massa"] = input("Você gosta de massas? ").strip().lower()

    resultado = planejar_refeicao(fatos)
    print("\n" + resultado)

sistema_especialista()


