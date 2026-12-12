import artes
from dados import BOSSES
import funcoes


def criar_jogador():
    funcoes.limpar_tela()
    print(artes.ARTE_TITULO)
    funcoes.esperar_enter("Pressione ENTER para continuar.")

    funcoes.limpar_tela()
    funcoes.caixa_dialogo(
        "Sistema",
        "A tua maquina explodiu apos uma sabotagem. Bateste com a cabeca e acordaste sem memoria.",
    )

    funcoes.limpar_tela()
    print(artes.ARTE_GUIA)
    funcoes.caixa_dialogo(
        "Guia Misterioso",
        "Ei! Derrota os bosses, volta a casa e executa git clone no PC Unix para recuperar o teu codigo!",
    )

    funcoes.limpar_tela()
    nome = input("Indica o nome da tua personagem: ").strip() or "Dev_Sem_Memoria"
    return {
        "nome": nome,
        "hp": 100,
        "hp_max": 100,
        "level": 1,
        "forca": 3,
        "exp": 0,
        "exp_prox": 40,
        "bits": 25,
        "inventario": ["Pocao de Cura"],
        "bau": ["Pocao de Cura"],
        "status": "vivo",
        "local": "casa",
        "bosses_derrotados": [],
        "repos_liberados": [],
        "repos_clonados": [],
        "plot_ativado": False,
    }


def executar_plot_twist(jogador):
    funcoes.limpar_tela()
    print(artes.ARTE_TERRY)
    funcoes.caixa_dialogo(
        "Memoria Restaurada",
        f"Todo o codigo original voltou! Nao eras apenas {jogador['nome']}... es TERRY A DAVIS!",
    )

    funcoes.limpar_tela()
    print(artes.ARTE_IMPOSTOR)
    funcoes.caixa_dialogo(
        "Bob Adalberto Terceiro Secundario",
        "Era eu todo o tempo a fingir ser o teu guia! Agora prepara-te para perder o teu trono!",
    )

    resultado = funcoes.batalhar(jogador, BOSSES["impostor"])
    if resultado == "vitoria":
        jogador["nome"] = "Terry A Davis"
        funcoes.limpar_tela()
        print(artes.ARTE_TERRY)
        funcoes.caixa_dialogo(
            "Trono Restaurado",
            "Bob Adalberto Terceiro Secundario foi derrotado! Terry A Davis reassume o trono de Programador mais inteligente vivo!",
        )
        funcoes.mostrar_status(jogador)
        return True
    return False


def main():
    jogador = criar_jogador()

    while jogador["status"] == "vivo":
        funcoes.desenhar_mapa_e_ambiente(jogador)
        local = jogador["local"]

        opcoes = []

        if local == "casa":
            opcoes.append(("Sai de casa (ir para a Praca do Kernel)", "ir_praca"))
            opcoes.append(("Abrir o bau de metal", "bau"))
            opcoes.append(("Usar o computador Unix (git clone / terminal)", "pc"))

        elif local == "praca":
            opcoes.append(("Voltar para a tua casa", "ir_casa"))
            opcoes.append(("Vai para a cabana da feiticeira", "ir_feiticeira"))
            opcoes.append(("Vai para o Laboratorio do Kernel (Linus Torvalds)", "ir_laboratorio"))
            opcoes.append(("Vai para o Arquivo C Original (Dennis Ritchie)", "ir_arquivo_c"))
            opcoes.append(("Vai para a Torre do Codigo Livre (Richard Stallman)", "ir_torre_gnu"))
            opcoes.append(("Vai para o Templo do Codigo Antigo (Grace Hopper)", "ir_templo"))
            opcoes.append(("Explorar arredores (enfrentar bug aleatorio)", "explorar"))

        elif local == "feiticeira":
            opcoes.append(("Comprar pocao de cura / falar com a feiticeira", "loja"))
            opcoes.append(("Sair para a Praca do Kernel", "ir_praca"))

        elif local == "laboratorio":
            if "linus" not in jogador["bosses_derrotados"]:
                opcoes.append(("Desafiar Linus Torvalds", "boss_linus"))
            else:
                opcoes.append(("Examinar servidores (Linus ja derrotado)", "info_linus"))
            opcoes.append(("Sair para a Praca do Kernel", "ir_praca"))

        elif local == "arquivo_c":
            if "dennis" not in jogador["bosses_derrotados"]:
                opcoes.append(("Desafiar Dennis Ritchie", "boss_dennis"))
            else:
                opcoes.append(("Examinar terminais C (Dennis ja derrotado)", "info_dennis"))
            opcoes.append(("Sair para a Praca do Kernel", "ir_praca"))

        elif local == "torre_gnu":
            if "stallman" not in jogador["bosses_derrotados"]:
                opcoes.append(("Desafiar Richard Stallman", "boss_stallman"))
            else:
                opcoes.append(("Examinar compiladores (Stallman ja derrotado)", "info_stallman"))
            opcoes.append(("Sair para a Praca do Kernel", "ir_praca"))

        elif local == "templo":
            if "grace" not in jogador["bosses_derrotados"]:
                opcoes.append(("Desafiar Grace Hopper", "boss_grace"))
            else:
                opcoes.append(("Examinar altar (Grace ja derrotada)", "info_grace"))
            opcoes.append(("Sair para a Praca do Kernel", "ir_praca"))

        opcoes.append(("Usar item do inventario", "usar_item"))
        opcoes.append(("Visualizar status completo", "status"))
        opcoes.append(("Sair do jogo", "sair"))

        print("\nACOES DISPONIVEIS:")
        for idx, (texto, _) in enumerate(opcoes, start=1):
            print(f"{idx}. {texto}")

        escolha = input("\nO que fazes? ").strip()
        if not escolha.isdigit() or not (1 <= int(escolha) <= len(opcoes)):
            print("\nComando invalido! Escolhe um numero da lista.")
            funcoes.esperar_enter("Pressione ENTER para continuar.")
            continue

        acao = opcoes[int(escolha) - 1][1]

        destinos = {
            "ir_praca": "praca",
            "ir_casa": "casa",
            "ir_feiticeira": "feiticeira",
            "ir_laboratorio": "laboratorio",
            "ir_arquivo_c": "arquivo_c",
            "ir_torre_gnu": "torre_gnu",
            "ir_templo": "templo",
        }

        if acao in destinos:
            jogador["local"] = destinos[acao]
        elif acao == "bau":
            funcoes.abrir_bau(jogador)
        elif acao == "pc":
            evento = funcoes.computador_unix(jogador)
            if evento == "plot_twist":
                venceu = executar_plot_twist(jogador)
                funcoes.limpar_tela()
                if not venceu:
                    print(artes.ARTE_GAME_OVER)
                    funcoes.esperar_enter("Pressione ENTER para continuar.")
                break
        elif acao == "loja":
            funcoes.loja_feiticeira(jogador)
        elif acao == "explorar":
            res = funcoes.enfrentar_monstro_aleatorio(jogador)
            if res in ("derrota", "sair"):
                funcoes.limpar_tela()
                print(artes.ARTE_GAME_OVER)
                funcoes.esperar_enter("Pressione ENTER para continuar.")
                break
        elif acao.startswith("boss_"):
            boss_id = acao.replace("boss_", "")
            boss = BOSSES[boss_id]
            res = funcoes.batalhar(jogador, boss)
            if res == "vitoria":
                jogador["bosses_derrotados"].append(boss_id)
                jogador["repos_liberados"].append(boss["repo_url"])
                funcoes.limpar_tela()
                print(artes.ARTE_GUIA)
                funcoes.caixa_dialogo(
                    "Guia Misterioso",
                    f"Boa! Volta a casa e executa no PC Unix: git clone {boss['repo_url']}",
                )
            elif res in ("derrota", "sair"):
                funcoes.limpar_tela()
                print(artes.ARTE_GAME_OVER)
                funcoes.esperar_enter("Pressione ENTER para continuar.")
                break
        elif acao.startswith("info_"):
            funcoes.limpar_tela()
            print("Este boss ja foi derrotado e o fragmento dele ja foi libertado para git clone em casa.")
            funcoes.esperar_enter("Pressione ENTER para continuar.")
        elif acao == "usar_item":
            funcoes.usar_item(jogador)
        elif acao == "status":
            funcoes.mostrar_status(jogador)
        elif acao == "sair":
            jogador["status"] = "saiu"
            funcoes.limpar_tela()
            print("Terminaste a aventura.")
            print(artes.ARTE_GAME_OVER)
            funcoes.esperar_enter("Pressione ENTER para continuar.")
            break


if __name__ == "__main__":
    main()