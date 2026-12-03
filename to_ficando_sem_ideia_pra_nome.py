"""
███ █   █ ████   ███  ████  █████  ████   
 █░░██ ██░█░░░█ █ ░░█ █░░░█  ░█░░░█ ░░░░  
 █░░█░█ █░████░░█░ ░█░████░░  █░░░░███░░░ 
 █░░█░░░█░█░░░░ █░░ █░█░░█░ ░ █░░   ░░█   
███░█░░ █░█░░░░░ ███ ░█░░░█░  █░░ ████░░  
 ░░░ ░░  ░░░░     ░░░ ░░░  ░   ░░  ░░░░ ░ 
  ░░░ ░   ░ ░      ░░░  ░   ░   ░   ░░░░  
"""
from datetime import datetime
import random

"""
 ███   ███  █   █  ███  █   █ ████   ███   ████   
█ ░░░ █ ░░█ ██ ██░█ ░░█ ██  █░█░░░█ █ ░░█ █ ░░░░  
█░ ░░░█░ ░█░█░█ █░█████░█░█ █░█░░░█░█░ ░█░ ███░░░ 
█░░   █░░ █░█░░░█░█░░░█░█░░██░█░░ █░█░░ █░░ ░░█   
 ███   ███ ░█░░ █░█░░░█░█░░ █░████ ░░███ ░████░░  
  ░░░   ░░░ ░░░  ░░░░  ░░░░  ░░░░░░ ░ ░░░ ░░░░░ ░ 
   ░░░   ░░░  ░   ░ ░   ░ ░   ░ ░░░░   ░░░  ░░░░  
"""
def shw(*shwcmd, sp=" ", nd="\n"):
    print(*shwcmd, sep=sp, end=nd)
def utype(utypecmd):
    input(utypecmd)
def intype(intcmd):
    while True:
        try:
            return int(input(intcmd))
        except ValueError:
            print("Por favor, digite um número inteiro válido")
def floatype(flcmd):
    while True:
        try:
            return float(input(flcmd))
        except ValueError:
            print("Por favor, digite uma float válida")

#Aqui começa o jogo
def mostraDobro(n): #q1
    return n * 2   

def ehPar(prn): #q2
    if prn % 2 == 0:
        #return "É Par!" #Por incrivel que pareça isso vai me poupar de escrevar muitas linhas de código
        return True #Decidi seguir a lista e retornar um bool, vai que a prof desconsidere e tire ponto :(
    else:
        #return "Não é Par :("
        return False

def vpn0(val): #q3
    if val > 0:
        return "Positivo"
    elif val == 0:
        return "Zero"
    else:
        return "Negativo"

def hdd(): #q4
    hrio = datetime.now().hour
    if 0 <= hrio <= 12:
        return "Bom dia!"
    elif 13 <= hrio <= 17:
        return "Boa tarde!"
    elif 18 <= hrio <= 23:
        return "Boa noite!"

def tvp(n1, n2, n3): #q5
    return f"Á média é: {(n1+n2+n3)/3}"

def noal(noal1, noal2, noal3): #q6
    nms = sorted ([noal1, noal2, noal3])
    return nms

def tshms(sec): #q7
    hrs = sec // 3600
    minu = (sec % 3600) // 60
    sec = sec % 60
    return f"{hrs} horas, {minu} minutos e {sec} segundos"

#Pausa pra jantar e volto a trabalhar amanhã ou ainda hoje :b

#Voltei no dia seguinte
#Objetivo: terminar o restante da questões (8-15)

def ni_max(n1, n2, n3): #q8
    max_func = max(n1, n2, n3) #max: ver qual é o maior da  apresentada
    return max_func

def dds(ddsg): #q9
    if ddsg in {"segunda", "Segunda", 'segunda-feira', 'Segunda-Feira', 'Segunda-feira', "segunda-Feira", "terça", "Terça", 'terça-feira', 'Terça-Feira', 'Terça-feira'}:
        return ":("
    elif ddsg in {"quarta", "Quarta", 'quarta-feira', 'Quarta-Feira', 'Quarta-feira', "quarta-Feira", "quinta", "Quinta", 'quinta-feira', 'Quinta-Feira', 'Quinta-feira', 'quinta-Feira'}:
        return ":|"
    if ddsg in {"sexta", "Sexta", 'sexta-feira', 'Sexta-Feira', 'Sexta-feira', 'sábado', 'Sábado', 'sabado', 'Sabado', 'domingo', 'Domingo'}:
        return ":)"

def pmath(a, b, op): #q10
    if op == 'soma':
        return a + b
    elif op == 'subtração':
        return a - b
    elif op == 'multiplicação':
        return a * b
    elif op == 'divisão':
        return a / b
    elif op == 'exponenciação':
        return a ** b
    elif op == 'raiz':
        x = a
        y = b
        for i in range(100):
            x = (x + a / x) / b
        return x

def ho_pf(horario): #q11
    if 0 <= horario <= 45:
        return "1º Tempo"
    elif 45 < horario <= 90:
        return "2º Tempo"
    elif 90 <= horario <= 120:
        return "prorrogação"
    else:
        return "Error: Invalid instant"

def quemGanhou(a, b): #q12
    ttl = a + b
    
    if ttl == 0:
        return "Nenhum voto registrado."

    perc1 = (a / ttl) * 100
    perc2 = (b / ttl) * 100

    if a > b:
        resultado = "Candidato 1 venceu!"
    elif a < b:
        resultado = "Candidato 2 venceu!"
    else:
        resultado = "Empate!"

    return (
        f"Candidato 1: {perc1:.0f}% dos votos\n"
        f"Candidato 2: {perc2:.0f}% dos votos\n"
        f"{resultado}"
    )

def JoKenPo(a, b): #q13
    opc = ['pedra', 'papel', 'tesoura']
    if a not in opc or b not in opc:
        return "Error"
    if a == 'pedra' and b == 'tesoura' or a == 'tesoura' and b == 'papel' or a == 'papel' and b == 'pedra':
        return "Jogador 1 é o vencedor"
    elif a == b:
        return "Empate"
    else:
        return "Jogador 2 é o vencedor"

def JoKenPo_wCOM(a): #extra
    opc = ['pedra', 'papel', 'tesoura']
    COM_r = random.choice(opc)
    shw(f"Você >>> {a}")
    shw(f"COM >>> {COM_r}")
    if a not in opc:
        return "Error"
    if a == 'pedra' and COM_r == 'tesoura' or a == 'tesoura' and COM_r == 'papel' or a == 'papel' and COM_r == 'pedra':
        return "Jogador 1 é o vencedor"
    elif a == COM_r:
        return "Empate"
    else:
        return "COM é o vencedor"

def val_date(data_str):
    try:
        datetime.strptime(data_str, "%d/%m/%Y")
        return True
    except ValueError:
        return False

def inv_crime():
    perguntas = [
        "Telefonou para a vítima?",
        "Esteve no local do crime?",
        "Mora perto da vítima?",
        "Devia para a vítima?",
        "Já trabalhou com a vítima?"
    ]

    res_p = 0

    for per in perguntas:
        while True:
            res = input(f"{per} (s/n): ").strip().lower()
            if res in ("s", "sim"):
                res_p += 1
                break
            elif res in ("n", "nao", "não"):
                break
            else:
                print("Resposta inválida. Digite 's' para sim ou 'n' para não.")

    if res_p == 2:
        return "Suspeita"
    elif 3 <= res_p <= 4:
        return "Cúmplice"
    elif res_p == 5:
        return "Assassino"
    else:
        return "Inocente"


"""
████  █      ███  █   █  ███  ████   ███  █   █ █   █ ████    
█░░░█ █░    █ ░░█  █ █ ░█ ░░░ █░░░█ █ ░░█ █░  █░██  █░█░░░█   
████░░█░░   █████░  █ ░ █░ ██░████░░█░ ░█░█░░ █░█░█ █░█░░░█░  
█░░░░ █░░   █░░░█░░ █░ ░█░░ █░█░░█░ █░░ █░█░░ █░█░░██░█░░ █░░ 
█░░░░░█████ █░░░█░░ █░░  ███ ░█░░░█░ ███ ░░███ ░█░░ █░████ ░░ 
 ░░    ░░░░░ ░░  ░░  ░░   ░░░ ░░░  ░  ░░░ ░ ░░░ ░░░  ░░░░░░ ░ 
  ░     ░░░░░ ░   ░   ░    ░░░  ░   ░  ░░░   ░░░  ░   ░ ░░░░  
"""

#q1 = mostraDobro(5)
#shw(q1)

#q2 = ehPar(4)
#shw(q2)

#q3 = vpn0(-2)
#shw(q3)

#q4 = hdd()
#shw(q4)

#q5 = tvp(7, 8, 9)
#shw(q5)

#q6 = noal("Carlos", "Ana", "Bruno")
#shw(q6)

#q7 = tshms(3665)
#shw(q7)

#q8 = ni_max(10, 25, 7)
#shw(q8)

#q9 = dds("sexta")
#shw(q9)

#q10 = pmath(10, 5, "soma")
#shw(q10)

#q11 = ho_pf(52)
#shw(q11)

#q12 = quemGanhou(10000, 15000)
#shw(q12)

#q13 = JoKenPo("pedra", "tesoura")
#shw(q13)

#extra = JoKenPo_wCOM("papel")
#shw(extra)

#q14 = val_date("29/02/2024")
#shw(q14)

#q15 = inv_crime()
#shw(q15)
