import artes
from dados import BOSSES
import funcoes as fn


def main():
    fn.cena(artes.ARTE_TITULO, "THE LAST COMMIT", "Apos uma sabotagem, sua maquina explodiu e voce despertou sem suas memorias.")
    fn.cena(artes.ARTE_GUIA, "O Guia", "Derrote os guardioes, retorne a sua residencia e utilize o computador Unix para clonar os repositorios.")

    fn.cls()
    nome = input("Informe o nome do seu personagem: ").strip()
    if nome == "":
        nome = "Viajante"

    jog = {
        "nome": nome,
        "hp": 100,
        "hp_max": 100,
        "lvl": 1,
        "frc": 3,
        "exp": 0,
        "exp_p": 40,
        "bits": 25,
        "inv": ["Pocao de Cura"],
        "bau": ["Pocao de Cura"],
        "loc": "casa",
        "mortos": [],
        "urls": [],
        "clones": [],
        "plot": False,
    }

    while True:
        fn.mapa(jog)
        loc = jog["loc"]
        ops = []

        if loc == "casa":
            ops.append(("Sair de casa (dirigir-se a Praca do Kernel)", "ir_praca"))
            ops.append(("Abrir o bau metalico", "bau"))
            ops.append(("Acessar o computador Unix", "pc"))
        elif loc == "praca":
            ops.append(("Retornar para sua residencia", "ir_casa"))
            ops.append(("Dirigir-se a cabana de Kathleen Booth", "ir_feiticeira"))
            ops.append(("Dirigir-se ao Laboratorio do Kernel (Linus Torvalds)", "ir_laboratorio"))
            ops.append(("Dirigir-se ao Arquivo C Original (Dennis Ritchie)", "ir_arquivo_c"))
            ops.append(("Dirigir-se a Torre do Codigo Livre (Richard Stallman)", "ir_torre_gnu"))
            ops.append(("Dirigir-se ao Templo do Codigo Antigo (Grace Hopper)", "ir_templo"))
            ops.append(("Explorar os arredores", "bug"))
        elif loc == "feiticeira":
            ops.append(("Negociar com Kathleen Booth", "loja"))
            ops.append(("Retornar a Praca do Kernel", "ir_praca"))
        elif loc == "laboratorio":
            if "linus" not in jog["mortos"]:
                ops.append(("Desafiar Linus Torvalds", "boss_linus"))
            else:
                ops.append(("Linus Torvalds ja foi derrotado", "nada"))
            ops.append(("Retornar a Praca do Kernel", "ir_praca"))
        elif loc == "arquivo_c":
            if "dennis" not in jog["mortos"]:
                ops.append(("Desafiar Dennis Ritchie", "boss_dennis"))
            else:
                ops.append(("Dennis Ritchie ja foi derrotado", "nada"))
            ops.append(("Retornar a Praca do Kernel", "ir_praca"))
        elif loc == "torre_gnu":
            if "stallman" not in jog["mortos"]:
                ops.append(("Desafiar Richard Stallman", "boss_stallman"))
            else:
                ops.append(("Richard Stallman ja foi derrotado", "nada"))
            ops.append(("Retornar a Praca do Kernel", "ir_praca"))
        elif loc == "templo":
            if "grace" not in jog["mortos"]:
                ops.append(("Desafiar Grace Hopper", "boss_grace"))
            else:
                ops.append(("Grace Hopper ja foi derrotada", "nada"))
            ops.append(("Retornar a Praca do Kernel", "ir_praca"))

        ops.append(("Utilizar item do inventario", "item"))
        ops.append(("Consultar status", "status"))
        ops.append(("Encerrar jornada", "sair"))

        i = 1
        for txt, _ in ops:
            print(f"{i}. {txt}")
            i = i + 1

        esc = input("\nSelecione uma opcao: ").strip()
        if not esc.isdigit():
            continue
        num = int(esc)
        if num < 1 or num > len(ops):
            continue

        ac = ops[num - 1][1]

        if ac == "ir_praca":
            jog["loc"] = "praca"
        elif ac == "ir_casa":
            jog["loc"] = "casa"
        elif ac == "ir_feiticeira":
            jog["loc"] = "feiticeira"
        elif ac == "ir_laboratorio":
            jog["loc"] = "laboratorio"
        elif ac == "ir_arquivo_c":
            jog["loc"] = "arquivo_c"
        elif ac == "ir_torre_gnu":
            jog["loc"] = "torre_gnu"
        elif ac == "ir_templo":
            jog["loc"] = "templo"
        elif ac == "bau":
            fn.bau(jog)
        elif ac == "pc":
            ev = fn.abrir_pc(jog)
            if ev == "plot":
                fn.cena(artes.ARTE_TERRY, "MEMORIA RESTAURADA", f"Todas as lembrancas retornaram! Voce nao era apenas {nome}... voce e TERRY A DAVIS!")
                fn.cena(artes.ARTE_IMPOSTOR, "BOB ADALBERTO TERCEIRO SECUNDARIO", "Fui eu quem guiou seus passos para tomar o seu lugar. Prepare-se para o duelo final!")
                res = fn.batalha(jog, BOSSES["impostor"])
                if res == "vitoria":
                    jog["nome"] = "Terry A Davis"
                    fn.cena(artes.ARTE_TERRY, "VITORIA FINAL", "Terry A Davis derrotou o impostor e reassumiu legitimamente o seu trono!")
                else:
                    fn.cena(artes.ARTE_GAME_OVER, "FIM DE JOGO", "Voce sucumbiu diante do impostor.")
                break
        elif ac == "loja":
            fn.loja(jog)
        elif ac == "bug":
            res = fn.bug(jog)
            if res == "derrota" or res == "sair":
                fn.cena(artes.ARTE_GAME_OVER, "FIM DE JOGO", "Sua jornada chegou ao fim.")
                break
        elif ac.startswith("boss_"):
            b_id = ac.replace("boss_", "")
            b = BOSSES[b_id]
            res = fn.batalha(jog, b)
            if res == "vitoria":
                jog["mortos"].append(b_id)
                jog["urls"].append(b["url"])
                fn.cena(artes.ARTE_GUIA, "FRAGMENTO LIBERADO", f"Retorne a sua residencia e execute no computador Unix: git clone {b['url']}")
            elif res == "derrota" or res == "sair":
                fn.cena(artes.ARTE_GAME_OVER, "FIM DE JOGO", "Sua jornada chegou ao fim.")
                break
        elif ac == "item":
            fn.usar_item(jog)
        elif ac == "status":
            fn.status(jog)
        elif ac == "sair":
            fn.cena(artes.ARTE_GAME_OVER, "ENCERRAMENTO", "Ate a proxima jornada.")
            break


if __name__ == "__main__":
    main()
