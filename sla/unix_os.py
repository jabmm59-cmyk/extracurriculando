import artes
from dados import BOSSES


def cmp(jogador, limpar_tela, esperar_enter):
    repos = [b for b_id, b in BOSSES.items() if b_id != "impostor"]
    clones = len(repos)
    arquivos = ["notas_sabotagem.txt", "README.md"] + jogador["repos_clonados"]
    user = jogador["nome"].lower().replace(" ", "_")

    while True:
        limpar_tela()
        print(artes.ARTE_COMPUTADOR)
        print("Bem-vindo ao TEMPLE-UNIX! Escreve 'help' para ver os comandos.\n")
        cmd = input(f"{user}@temple-unix:~$ ").strip()

        if cmd == "help":
            print("\nComandos disponiveis:")
            print("  ls                  - lista ficheiros no diretorio")
            print("  cat <ficheiro>      - le o conteudo de um ficheiro")
            print("  calc <a op b>       - calculadora (ex: calc 12 * 8)")
            print("  whoami              - mostra a identidade atual do utilizador")
            print("  git status          - mostra fragmentos libertados e clonados")
            print("  git clone <url>     - clona um fragmento libertado por um boss")
            print("  clear               - limpa o ecra")
            print("  exit                - desliga o terminal e volta para o quarto")
            esperar_enter("Pressione ENTER para continuar.")

        elif cmd == "ls":
            print("\n" + "  ".join(arquivos_locais))
            esperar_enter("Pressione ENTER para continuar.")

        elif cmd.startswith("cat "):
            arq = cmd[4:].strip()
            print()
            if arq == "notas_sabotagem.txt":
                print("[LOG RECUPERADO]: Explosao detetada na bancada. Identidade do guia: Bob Adalberto Terceiro Secundario.")
            elif arq == "README.md":
                print("Objetivo: Derrota os bosses para libertar os URLs e executa 'git clone <url>'.")
            elif arq in jogador["repos_clonados"]:
                print(f"[CODIGO FONTE DE {arq}]: Fragmento integro! Pronto para reconstrucao.")
            else:
                print(f"cat: {arq}: Ficheiro ou diretorio inexistente")
            esperar_enter("Pressione ENTER para continuar.")

        elif cmd.startswith("calc "):
            expr = cmd[5:].strip()
            partes = expr.split()
            print()
            if len(partes) == 3 and partes[1] in ("+", "-", "*", "/"):
                try:
                    a, op, b = float(partes[0]), partes[1], float(partes[2])
                    if op == "+":
                        print(a + b)
                    elif op == "-":
                        print(a - b)
                    elif op == "*":
                        print(a * b)
                    elif op == "/":
                        print("Erro: divisao por zero" if b == 0 else a / b)
                except ValueError:
                    print("Uso correto: calc 10 + 5")
            else:
                print("Uso correto: calc <num1> <+|-|*|/> <num2>")
            esperar_enter("Pressione ENTER para continuar.")

        elif cmd == "whoami":
            print()
            if len(jogador["repos_clonados"]) >= total_clones:
                print("terry_a_davis (MEMORIA RESTAURADA!)")
            else:
                print(f"{user} (identidade fragmentada)")
            esperar_enter("Pressione ENTER para continuar.")

        elif cmd == "git status":
            print("\nFragmentos libertados para clone:")
            if not jogador["repos_liberados"]:
                print("  (Nenhum ainda. Derrota bosses para libertar URLs de git clone!)")
            for url in jogador["repos_liberados"]:
                print(f"  - {url}")
            print(f"Clonados no disco ({len(jogador['repos_clonados'])}/{clones}): {jogador['repos_clonados']}")
            esperar_enter("Pressione ENTER para continuar.")

        elif cmd.startswith("git clone "):
            url = cmd[10:].strip()
            print()
            alvo = next((b for b in repos_bosses if b["repo_url"] == url), None)
            if alvo and url in jogador["repos_liberados"]:
                arq_nome = boss_alvo["arquivo_repo"]
                if arq_nome not in jogador["repos_clonados"]:
                    jogador["repos_clonados"].append(arq_nome)
                    arquivos_locais.append(arq_nome)
                    print(f"A clonar {url}... 100% concluido! Ficheiro '{arq_nome}' guardado.")
                else:
                    print("Esse repositorio ja foi clonado!")

                esperar_enter("Pressione ENTER para continuar.")

                if len(jogador["repos_clonados"]) >= total_clones and not jogador["plot_ativado"]:
                    jogador["plot_ativado"] = True
                    limpar_tela()
                    print("[ALERTA DO SISTEMA]: Todos os git clones reunidos! A reconstruir memoria original...")
                    esperar_enter("Pressione ENTER para continuar.")
                    return "plot_twist"
            else:
                print("fatal: repositorio nao encontrado ou acesso negado (derrota o boss correspondente primeiro!).")
                esperar_enter("Pressione ENTER para continuar.")

        elif cmd == "clear":
            continue

        elif cmd == "exit":
            print("\nA sair do TEMPLE-UNIX...")
            esperar_enter("Pressione ENTER para continuar.")
            return "normal"

        else:
            if cmd:
                print(f"\nsh: comando nao encontrado: {cmd}")
                esperar_enter("Pressione ENTER para continuar.")