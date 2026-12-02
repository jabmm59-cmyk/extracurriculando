#imports
from datetime import datetime

#Comandinhos personalizados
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
        return "É Par!" #Por incrivel que pareça isso vai me poupar de escrevar muitas linhas de código
    else:
        return "Não é Par :("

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