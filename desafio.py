menu = """

[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
[c] Cadastrar usuário
[cc] Criar conta corrente

=> """

def sacar_valor(*, saldo, valor,numero_saques, limite_saques, extrato, limite):
    excedeu_saldo = valor > saldo

    excedeu_limite = valor > limite

    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        return "Operação falhou! Você não tem saldo suficiente."

    elif excedeu_limite:
        return "Operação falhou! O valor do saque excede o limite."

    elif excedeu_saques:
        return "Operação falhou! Número máximo de saques excedido."

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        return saldo, extrato
    
    return "Operação falhou! O valor informado é inválido." 

def depositar_valor(valor, saldo, extrato,/):
    if valor > 0:
        extrato += f"Depósito: R$ {valor:.2f}\n"
        saldo += valor
        return saldo, extrato

    return "Operação falhou! O valor informado é inválido." 

def exibir_extrato(saldo,/,*,extrato):
    
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def cadastrar_user(lista,**kwargs):
    for i in lista:
        if kwargs.get('cpf') == i.get('cpf'):
            raise ValueError('CPF já cadastrado!')
    return lista.append(kwargs)

def cadastrar_conta(NUMERO_AGENCIA,usuarios,numero_conta,cpf,contas):
    for user in usuarios:
        if cpf in user.get("cpf"):
            numero_conta += 1
            dados_conta = {"CPF": cpf, "conta": numero_conta, "agencia": NUMERO_AGENCIA }
            contas.append(dados_conta)
            return numero_conta
        else: 
            print("CPF não encontrado")

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
usuarios = []
contas = []
NUMERO_AGENCIA = "0001"
numero_conta = 0

while True:

    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = depositar_valor(valor, saldo, extrato)
        print(saldo)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        
        saldo, extrato = sacar_valor(
                saldo=saldo, valor=valor, numero_saques=numero_saques, 
                limite_saques=LIMITE_SAQUES, extrato=extrato, limite=limite
            )
        print(saldo)
    
    elif opcao == "c":
        
        nome = input('Inisira seu nome completo: ')
        cpf = input('Insira seu CPF: ').replace('.','').replace('-', '')
        dt_nasc = input('insira sua data de nascimento no formato dd/mm/aaaa:')
        endereco = input('Insira seu endereço: ')
        
        cadastrar_user(usuarios,nome=nome, cpf=cpf, dt_nasc=dt_nasc, endereco=endereco)
        print(usuarios)
    
    elif opcao == "cc":
        cpf = input("Insira o CPF do usuário.").replace(".","").replace("-","")
        numero_conta += cadastrar_conta(NUMERO_AGENCIA,usuarios,numero_conta,cpf,contas)
        print(contas)
    elif opcao == "e":
        exibir_extrato(saldo, extrato=extrato)

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")
