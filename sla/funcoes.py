import os
import artes

def shw(*msg, sp=" ", nd="\n"):
    print(*msg, sep=sp, end=nd)

def utype(in):
    input(in)

def intype(in):
    while True:
        try:
            int(utype(in))
        except ValueError:
            shw("Número Invalido")

def cls():
    if os.system("cls" if os.name == "nt" else "clear") != 0:
        print("\n" * 40)

def enter():
    shw("\nPressione a tecla ENTER para continuar")

def shw_cena(art, tit, txt):
    cls()
    if art:
        shw(art)
    shw(f"\n[{tit}]")
    shw(txt)
    enter
