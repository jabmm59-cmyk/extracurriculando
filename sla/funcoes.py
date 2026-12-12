import os
import random
import time
import artes
from dados import LOCAIS
from unix_os import rodar_computador_real


def clean():
    code = os.system("cls" if os.name == "nt" else "clear")
    if code != 0:
        print("\n" * 45)


def pdt(mensagem="Pressione ENTER para continuar."):
    input(f"\n{mensagem}")


def dialogo(falante, texto, atraso=0.008):
    largura = 68
    print("\n+" + "-" * (largura - 2) + "+")
    print(f"| * {falante.upper():<{largura - 6}} |")
    print("+" + "-" * (largura - 2) + "+")
    print("| ", end="")
    for ch in texto:
        print(ch, end="", flush=True)
        time.sleep(atraso)
    print("\n+" + "-" * (largura - 2) + "+")
    esperar_enter("Pressione ENTER para continuar.")


def local(jogador):
    clean()
    local_id = jogador["local"]
    local = LOCAIS[local_id]

    print("=" * 70)
    print(local["arte"])
    print(f"LOCAL ATUAL: {local['titulo']}")
    print(local["descricao"])

    vizinhos_nomes = [LOCAIS[v]["titulo"] for v in local["vizinhos"]]
    print(f"AO REDOR DE TI: {', '.join(vizinhos_nomes)}")
    print(
        f"STATUS -> HP: {jogador['hp']}/{jogador['hp_max']} | "
        f"LVL: {jogador['level']} | FORCA: {jogador['forca']} | "
        f"BITS: {jogador['bits']} | CLONES: {len(jogador['repos_clonados'])}/4"
    )
    print("=" * 70)


def status(jogador):
    clean()
    print("--- FICHA DO PROGRAMADOR ---")
    print(f"Nome: {jogador['nome']} | Estado: {jogador['status']}")
    print(f"HP: {jogador['hp']}/{jogador['hp_max']} | Level: {jogador['level']} | Forca: {jogador['forca']}")
    print(f"EXP: {jogador['exp']}/{jogador['exp_prox']} | Bits: {jogador['bits']}")
    print(f"Inventario: {jogador['inventario'] if jogador['inventario'] else 'Vazio'}")
    print(f"Bau de Casa: {jogador['bau'] if jogador['bau'] else 'Vazio'}")
    print(f"Repositorios libertados p/ clone: {jogador['repos_liberados']}")
    print(f"Repositorios ja clonados: {jogador['repos_clonados']}")
    print("----------------------------")
    esperar_enter("Pressione ENTER para continuar.")


def up_nivel(jogador):
    subiu = False
    while jogador["exp"] >= jogador["exp_prox"]:
        jogador["exp"] -= jogador["exp_prox"]
        jogador["level"] += 1
        jogador["forca"] *= 2
        jogador["hp"] = jogador["hp_max"]
        jogador["exp_prox"] = int(jogador["exp_prox"] * 1.5)
        print(f"\n>>> LEVEL UP! Level {jogador['level']}! HP restaurado e Forca dobrada para {jogador['forca']}! <<<")
        subiu = True
    if subiu:
        pdt("Pressione ENTER para continuar.")


def get_item(jogador):
    clean()
    if not jogador["inventario"]:
        print("O teu inventario esta vazio!")
        esperar_enter("Pressione ENTER para continuar.")
        return False

    print("--- INVENTARIO ---")
    for i, item in enumerate(jogador["inventario"], start=1):
        print(f"{i}. {item}")

    choose = input("\nEscreve o numero do item para usar (ou ENTER para cancelar): ").strip()
    if choose.isdigit():
        idx = int(choose) - 1
        if 0 <= idx < len(jogador["inventario"]):
            item = jogador["inventario"].pop(idx)
            if "Pocao" in item:
                cura = 40
                jogador["hp"] = min(jogador["hp_max"], jogador["hp"] + cura)
                print(f"Bebeste '{item}' e recuperaste {cura} de HP! ({jogador['hp']}/{jogador['hp_max']})")
            else:
                jogador["exp"] += 20
                print(f"Leste '{item}' e ganhaste 20 de EXP!")
                subir_nivel(jogador)
            esperar_enter("Pressione ENTER para continuar.")
            return True

    print("Nenhuma acao realizada.")
    pdt("Pressione ENTER para continuar.")
    return False


def abrir_bau(jogador):
    while True:
        limpar_tela()
        print("=== BAU DE METAL DA CASA ===")
        print(f"Itens no Bau: {jogador['bau'] if jogador['bau'] else 'Vazio'}")
        print(f"Teu Inventario: {jogador['inventario'] if jogador['inventario'] else 'Vazio'}")
        print("\n1. Guardar item do inventario no bau")
        print("2. Tirar item do bau para o inventario")
        print("3. Fechar bau")
        op = input("> ").strip()

        if op == "1":
            if not jogador["inventario"]:
                print("Nao tens itens no inventario.")
                esperar_enter("Pressione ENTER para continuar.")
                continue
            for i, item in enumerate(jogador["inventario"], start=1):
                print(f"{i}. {item}")
            idx = input("Numero do item para guardar: ").strip()
            if idx.isdigit() and 1 <= int(idx) <= len(jogador["inventario"]):
                item = jogador["inventario"].pop(int(idx) - 1)
                jogador["bau"].append(item)
                print(f"'{item}' guardado no bau.")
                esperar_enter("Pressione ENTER para continuar.")
        elif op == "2":
            if not jogador["bau"]:
                print("O bau esta vazio.")
                esperar_enter("Pressione ENTER para continuar.")
                continue
            for i, item in enumerate(jogador["bau"], start=1):
                print(f"{i}. {item}")
            idx = input("Numero do item para tirar: ").strip()
            if idx.isdigit() and 1 <= int(idx) <= len(jogador["bau"]):
                item = jogador["bau"].pop(int(idx) - 1)
                jogador["inventario"].append(item)
                print(f"'{item}' colocado no inventario.")
                esperar_enter("Pressione ENTER para continuar.")
        elif op == "3":
            break


def loja_feiticeira(jogador):
    while True:
        limpar_tela()
        print("=== CABANA DA FEITICEIRA ===")
        print(f"Os teus Bits: {jogador['bits']} | O teu HP: {jogador['hp']}/{jogador['hp_max']}")
        print("\n1. Comprar Pocao de Cura (15 bits)")
        print("2. Comprar Pergaminho de Sintaxe (25 bits)")
        print("3. Falar com a Feiticeira")
        print("4. Voltar")
        op = input("> ").strip()

        if op == "1":
            if jogador["bits"] >= 15:
                jogador["bits"] -= 15
                jogador["inventario"].append("Pocao de Cura")
                print("Compraste uma 'Pocao de Cura'!")
            else:
                print("Bits insuficientes! Derrota monstros ou bosses para ganhar bits.")
            esperar_enter("Pressione ENTER para continuar.")
        elif op == "2":
            if jogador["bits"] >= 25:
                jogador["bits"] -= 25
                jogador["inventario"].append("Pergaminho de Sintaxe")
                print("Compraste um 'Pergaminho de Sintaxe'!")
            else:
                print("Bits insuficientes!")
            esperar_enter("Pressione ENTER para continuar.")
        elif op == "3":
            caixa_dialogo(
                "Feiticeira",
                "Tem cuidado com o guia... o nome dele nos registos e Bob Adalberto Terceiro Secundario!",
            )
        elif op == "4":
            break


def batalhar(jogador, inimigo_base):
    inimigo = inimigo_base.copy()
    limpar_tela()
    if "arte" in inimigo:
        print(inimigo["arte"])
    caixa_dialogo(inimigo["nome"], "Prepara-te para compilar a ferro e fogo!")

    while inimigo["hp"] > 0 and jogador["hp"] > 0:
        limpar_tela()
        if "arte" in inimigo:
            print(inimigo["arte"])
        print(f"\n[{jogador['nome']} HP: {jogador['hp']}/{jogador['hp_max']} | {inimigo['nome']} HP: {inimigo['hp']}]")
        print("1. Atacar")
        print("2. Usar item")
        print("3. Fugir")
        print("4. Visualizar status")
        print("5. Sair do jogo")

        acao = input("Escolhe (1-5): ").strip()
        turno_inimigo = True
        houve_evento = False

        if acao == "1":
            sorte = random.randint(1, 6)
            dano = jogador["forca"] * 3 + sorte
            if random.random() < 0.2:
                dano *= 2
                print(f"\nCRITICO! Causaste {dano} de dano!")
            else:
                print(f"\nAtacaste e causaste {dano} de dano!")
            inimigo["hp"] = max(0, inimigo["hp"] - dano)
            houve_evento = True

        elif acao == "2":
            if not usar_item(jogador):
                turno_inimigo = False

        elif acao == "3":
            if random.random() < 0.5:
                print("\nEscapaste da batalha!")
                esperar_enter("Pressione ENTER para continuar.")
                return "fugiu"
            print("\nA fuga falhou!")
            houve_evento = True

        elif acao == "4":
            mostrar_status(jogador)
            turno_inimigo = False

        elif acao == "5":
            jogador["status"] = "saiu"
            return "sair"

        else:
            print("\nOpcao invalida.")
            esperar_enter("Pressione ENTER para continuar.")
            turno_inimigo = False

        if inimigo["hp"] > 0 and turno_inimigo:
            dano_inimigo = max(1, inimigo["forca"] + random.randint(-2, 4))
            jogador["hp"] = max(0, jogador["hp"] - dano_inimigo)
            print(f"{inimigo['nome']} contra-atacou e causou {dano_inimigo} de dano!")
            houve_evento = True

        if houve_evento:
            esperar_enter("Pressione ENTER para continuar.")

    if jogador["hp"] <= 0:
        jogador["status"] = "derrotado"
        return "derrota"

    limpar_tela()
    print(f"\nVITORIA! Derrotaste {inimigo['nome']}!")
    jogador["exp"] += inimigo["exp"]
    jogador["bits"] += inimigo.get("bits_recompensa", 10)
    print(f"+{inimigo['exp']} EXP | +{inimigo.get('bits_recompensa', 10)} Bits!")
    esperar_enter("Pressione ENTER para continuar.")
    subir_nivel(jogador)

    if random.random() < 0.6:
        jogador["inventario"].append("Pocao de Cura")
        print("\nDrop de batalha: encontraste uma 'Pocao de Cura'!")
        esperar_enter("Pressione ENTER para continuar.")

    return "vitoria"


def enfrentar_monstro_aleatorio(jogador):
    monstros = [
        {"nome": "Bug de Ponteiro Nulo", "hp": 25 + jogador["level"] * 8, "forca": 4 + jogador["level"] * 2, "exp": 20, "bits_recompensa": 10},
        {"nome": "Loop Infinito Selvagem", "hp": 30 + jogador["level"] * 8, "forca": 5 + jogador["level"] * 2, "exp": 25, "bits_recompensa": 12},
        {"nome": "Merge Conflict Espetral", "hp": 35 + jogador["level"] * 9, "forca": 6 + jogador["level"] * 2, "exp": 30, "bits_recompensa": 15},
    ]
    sorteado = random.choice(monstros)
    return batalhar(jogador, sorteado)


def computador_unix(jogador):
    return rodar_computador_real(jogador, limpar_tela, esperar_enter)