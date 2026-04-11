# Sistema de Gestão de Peças

import os
from openpyxl import Workbook

# Criar pasta de caixas automaticamente
if not os.path.exists("caixas"):
    os.makedirs("caixas")

# Listas principais
pecas = []
caixas = []
caixa_atual = []


# Função para validar peça
def validar_peca(peso, cor, comprimento):
    motivos_reprovacao = []

    if not (95 <= peso <= 105):
        motivos_reprovacao.append("Peso fora do padrão")

    if cor.lower() not in ["azul", "verde"]:
        motivos_reprovacao.append("Cor inválida")

    if not (10 <= comprimento <= 20):
        motivos_reprovacao.append("Comprimento fora do padrão")

    return len(motivos_reprovacao) == 0, motivos_reprovacao


# Função para gerar Excel da caixa
def gerar_excel_caixa(numero_caixa, caixa):
    wb = Workbook()
    ws = wb.active
    ws.title = f"Caixa {numero_caixa}"

    # Cabeçalho
    ws.append(["ID", "Peso", "Cor", "Comprimento"])

    # Dados
    for p in caixa:
        ws.append([p["id"], p["peso"], p["cor"], p["comprimento"]])

    caminho = f"caixas/caixa_{numero_caixa}.xlsx"
    wb.save(caminho)

    print(f"Arquivo salvo em: {caminho}")


# Função para adicionar peça na caixa
def adicionar_em_caixa(peca):
    global caixa_atual

    caixa_atual.append(peca)

    if len(caixa_atual) == 10:
        numero_caixa = len(caixas) + 1

        print(f"\nFechando caixa {numero_caixa}...")

        # Marcar número da caixa
        for p in caixa_atual:
            p["caixa"] = numero_caixa

        caixas.append(caixa_atual)

        # Gerar Excel
        gerar_excel_caixa(numero_caixa, caixa_atual)

        caixa_atual = []

        print(f"Caixa {numero_caixa} fechada com 10 peças!\n")


# Função para cadastrar peça
def cadastrar_peca():
    id_peca = len(pecas) + 1
    print(f"ID gerado automaticamente: {id_peca}")

    try:
        peso = float(input("Digite o peso: "))
        cor = input("Digite a cor: ")
        comprimento = float(input("Digite o comprimento: "))
    except ValueError:
        print("Erro: peso e comprimento devem ser números!")
        return

    aprovada, motivos = validar_peca(peso, cor, comprimento)

    peca = {
        "id": id_peca,
        "peso": peso,
        "cor": cor,
        "comprimento": comprimento,
        "status": "Aprovada" if aprovada else "Reprovada",
        "motivos": motivos if not aprovada else [],
        "caixa": None
    }

    pecas.append(peca)

    if aprovada:
        adicionar_em_caixa(peca)
        print("Peça APROVADA e armazenada na caixa!")
    else:
        print("Peça REPROVADA!")
        print("Motivos:")
        for m in motivos:
            print(f"- {m}")


# Função para listar peças
def listar_pecas():
    if not pecas:
        print("Nenhuma peça cadastrada.")
        return

    print("\n--- PEÇAS APROVADAS ---")
    for p in pecas:
        if p["status"] == "Aprovada":
            caixa = p["caixa"] if p["caixa"] else "Em aberto"
            print(f"ID: {p['id']} | Status: Aprovada | Caixa: {caixa}")

    print("\n--- PEÇAS REPROVADAS ---")
    for p in pecas:
        if p["status"] == "Reprovada":
            motivos_formatados = ", ".join(p["motivos"])
            print(f"ID: {p['id']} | Status: Reprovada | Motivos: {motivos_formatados}")


# Função para remover peça
def remover_peca():
    try:
        id_peca = int(input("Digite o ID da peça para remover: "))
    except ValueError:
        print("ID inválido!")
        return

    for p in pecas:
        if p["id"] == id_peca:
            pecas.remove(p)
            print("Peça removida com sucesso!")
            return

    print("Peça não encontrada.")


# Função para listar caixas
def listar_caixas():
    if not caixas:
        print("Nenhuma caixa fechada ainda.")
        return

    print("\n--- CAIXAS ---")
    for i, caixa in enumerate(caixas):
        print(f"Caixa {i + 1}: {len(caixa)} peças")


# Função para gerar relatório
def gerar_relatorio():
    aprovadas = 0
    reprovadas = 0
    motivos = {}

    for p in pecas:
        if p["status"] == "Aprovada":
            aprovadas += 1
        else:
            reprovadas += 1
            for m in p["motivos"]:
                motivos[m] = motivos.get(m, 0) + 1

    print("\n--- RELATÓRIO FINAL ---")
    print(f"Total aprovadas: {aprovadas}")
    print(f"Total reprovadas: {reprovadas}")

    print("\nMotivos de reprovação:")
    if motivos:
        for m, qtd in motivos.items():
            print(f"{m}: {qtd}")
    else:
        print("Nenhuma reprovação.")

    print(f"\nTotal de caixas utilizadas: {len(caixas)}")


# Menu principal
def menu():
    while True:
        print("\n===== MENU =====")
        print("1 - Cadastrar peça")
        print("2 - Listar peças")
        print("3 - Remover peça")
        print("4 - Listar caixas")
        print("5 - Gerar relatório")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_peca()
        elif opcao == "2":
            listar_pecas()
        elif opcao == "3":
            remover_peca()
        elif opcao == "4":
            listar_caixas()
        elif opcao == "5":
            gerar_relatorio()
        elif opcao == "0":
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida!")


# Execução
menu()