def linha(): 
    print("=========================================")

#função para verificar idade
def verif(ano, ano_nasc):
    if(ano - ano_nasc >= 18):
        print("Maior de Idade, acesso liberado")
    else: 
        print("É necessário possuir 18 anos ou mais!")

#função para cadastrar
def cads(): #implementar uma biblioteca no cadastro, junto com uma lista declarada externamente!!!!!!!!!!!!
    nome = str(input("Informe o seu nome completo:"))
    ano = int(input("Informe o ano atual:"))
    dia = int(input("Informe o dia em que você nasceu:"))
    mes = str(input("Informe o mês você nasceu (ex: Janeiro):"))
    ano_nasc = int(input("Informe o ano de Nascimento:"))
    print("Cadastro Concluído!")
    verif(ano, ano_nasc)
    return nome, dia, mes, ano, ano_nasc
    
#funções para verificar o saldo, depositar e sacar
saldo = 500.00 #variável global, mas que pode ser modificada em funções!
def dep():
    global saldo #como o saldo é variavel global, para alterar o valor dentro de uma função no Python, tem que escrever "global"
    depos = float(input("Insira o valor que deseja depositar:"))
    saldo += depos
    print(f"Você depositou R${depos}")

def saque():
    global saldo
    sacar = float(input("Insira o valor que deseja sacar:"))
    saldo -= sacar
    print(f"Você sacou R${sacar}")

#função para checar perfil, nele contem informações do cadastro feito e valor presente na variável "saldo"
def perfil(nome, dia, mes, ano_nasc, saldo): # Adicione os parâmetros aqui. Implentara visualização dos itemns da biblioteca após finaliza-la
    print(f"Nome: {nome}\nData de nascimento: {dia}/{mes}/{ano_nasc}\nValor disponível na conta: R${saldo}\nBonito(a) e com bom gosto!")

#função para transferências bancárias (pix/boleto)
def transferencia():
    global saldo 
    tr = int(input("Qual a forma de transferência?\n1 - Pix\n2 - Boleto\n"))
    match tr:
        case 1:
            print("Realizando pix...")
            pix = input("Insira a chave pix:")
            valor  = float(input("Qual valor deseja transferir?"))
            saldo -= valor
            print("Pix realizao com sucesso!")
        case 2: 
            print("Realizando pagamento de boleto...")
            bol = input("Insira o número do boleto:")
            val = float(input("Qual o valor do boleto?"))
            saldo -= val
            print("Pagamento realizado com sucesso!")
        case _:
            print("Opção inválida!")

linha()    
print("\tBANCO PRIMO RICO")
linha()
nome, dia, mes, ano, ano_nasc = cads() #para a variavel local da função se tornar global, basta igualar elas à chamada da função
linha()
print(f"Olá {nome}, seja bem vindo!")

while True:
    linha()
    ope = int(input("Qual operação o senhor deseja realizar?\n1 - Consultar saldo\n2 - Depositar\n3 - Sacar valor\n4 - Verificar Perfil\n5 - Realizar Transferência\n0 - Sair\n"))
    linha()
    match ope:
        case 1:
            print(f"Consultando saldo...\nSaldo de R${saldo}")
        case 2:
            print("Realizando depósito...")
            dep() 
        case 3:
            print("Realizando saque...")
            saque()
        case 4:
            print("Abrindo perfil...")
            perfil(nome, dia, mes, ano_nasc, saldo) #nesse caso, como vou imprimir dentro da função, vou apenas fazer a passagem por parâmetros, igual no C, coloco as váriaveis dentro da chamada da função
        case 5:
            print("Realizando transferência...")
            transferencia()
        case 0:
            print("Muito obrigado pela escolha!\nEncerrando...")
            break
        case _:
            print("Opção Inválida!")