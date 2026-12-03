
import random

def oraculo(p):
    p = input("Faça uma pergunta >>> ")
    n = random.randint(1, 4)
    if n == 1:
        return "Sim"
    elif n == 2:
        return "Não"
    elif n == 3:
        return "Talvez"
    else:
        return "Pergunte mais tarde"

def JoKenPo_wCOM(): #extra
    a = input(">>> ")
    opc = ['pedra', 'papel', 'tesoura']
    COM_r = random.choice(opc)
    print(f"Você >>> {a}")
    (f"COM >>> {COM_r}")
    if a not in opc:
        return "Error"
    if a == 'pedra' and COM_r == 'tesoura' or a == 'tesoura' and COM_r == 'papel' or a == 'papel' and COM_r == 'pedra':
        return "Jogador 1 é o vencedor"
    elif a == COM_r:
        return "Empate"
    else:
        return "COM é o vencedor"

def aventura():
    chos = input("escolha qual portão deseja entrar")
    drg = random.choice(["A", "B"])

    if drg == "A":
        tes = "B"
    else:
        tes = "A"

    w777 = random.randint(1, 10)

    if escolha != "A" and escolha != "B":
        return "Portão inválido!"

    elif escolha == tes and w777 > 5:
        return "Tesouro épico! Você venceu!"

    elif escolha == tes and w777 <= 5:
        return "Vitória parcial!"

    elif escolha == drg:
        return "Você encontrou o dragão! Perdeu tudo!"

print("===== MENU DE EXERCÍCIOS =====")
print("1 - Oráculo Digital")
print("2 - Pedra, Papel e Tesoura")
print("3 - Portão da Aventura")

while True:
    opcao = int(input("Escolha um exercício: ")).lower().strip()
    if opcao == 1:
        pergunta = input("Faça uma pergunta: ")
        q = oraculo(pergunta)
        print(q)
    elif opcao == 2:
        a = JoKenPo_wCOM()
        print(a)
    elif opcao == 3:
        print("A - Portão A")
        print("B - Portão B")
        z = aventura()
        print(z)
    else:
        print("Opção inválida!")
