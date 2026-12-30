MENU = """

Escolha uma opção:

[d] - Depositar
[s] - Sacar
[e] - Extrato
[q] - Sair


"""

LIMITE_POR_SAQUE = 500
LIMITE_SAQUES = 3


def depositar(conta):
    print("Depósito")
    valor = float(input("Digite o valor do depósito: "))

    if valor <= 0:
        print("Valor inválido para depósito.")
        return

    conta["saldo"] += valor
    conta["extrato"] += f"Depósito: R$ {valor:.2f}\n"
    print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")


def validar_saque(conta, valor):
    if conta["numero_saques"] >= LIMITE_SAQUES:
        return "Limite de saques atingido."
    if valor <= 0:
        return "Valor inválido para saque."
    if valor > LIMITE_POR_SAQUE:
        return "Valor do saque excede o limite."
    if valor > conta["saldo"]:
        return "Saldo insuficiente."
    return None


def sacar(conta):
    print("Saque")
    valor = float(input("Digite o valor do saque: "))

    erro = validar_saque(conta, valor)
    if erro:
        print(erro)
        return

    conta["saldo"] -= valor
    conta["extrato"] += f"Saque: R$ {valor:.2f}\n"
    conta["numero_saques"] += 1
    print(f"Saque de R$ {valor:.2f} realizado com sucesso.")


def mostrar_extrato(conta):
    print("\nExtrato bancário")
    print("-------------------------")
    print(conta["extrato"] or "Não foram realizadas movimentações.")
    print(f"Saldo atual: R$ {conta['saldo']:.2f}")
    print("-------------------------")


def main():
    conta = {"saldo": 0, "extrato": "", "numero_saques": 0}

    opcoes = {
        "d": depositar,
        "s": sacar,
        "e": mostrar_extrato,
    }

    while True:
        opcao = input(MENU)

        if opcao == "q":
            print("Saindo...")
            break

        if opcao in opcoes:
            opcoes[opcao](conta)
        else:
            print("Opção inválida.")


main()

