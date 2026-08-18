from time import sleep
import os
import subprocess
import sys

amarelo = "\033[33m"
verde = "\033[32m"
vermelho = "\033[31m"
negrito = "\033[1m"
reset = "\033[0m"

def verificar_pygame():
    try:
        import pygame
    except ImportError:
        print(f"{amarelo}Preparando o ambiente: Instalando 'pygame'...{reset}")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame"])
        except Exception as e:
            print(f"{vermelho}Erro crítico ao instalar dependências: {e}{reset}")
            sys.exit(1)
    pygame.mixer.init()
    limpar_tela()

def tocar_musica(arquivo, volume=0.2):
    import pygame
    caminho = f"Fenda Urbana/sons/{arquivo}"
    pygame.mixer.music.load(caminho)
    pygame.mixer.music.set_volume(volume)
    pygame.mixer.music.play(-1)

def parar_musica():
    import pygame
    pygame.mixer.music.stop()

def tocar_som(arquivo, volume=0.7):
    import pygame
    caminho = f"Fenda Urbana/sons/{arquivo}"
    som = pygame.mixer.Sound(caminho)
    som.set_volume(volume)
    som.play()

def morte(motivo_da_morte):
    parar_musica()
    print()
    tocar_som("game_over.wav")
    print(f"""{vermelho}
███╗   ███╗ ██████╗ ██████╗ ████████╗███████╗
████╗ ████║██╔═══██╗██╔══██╗╚══██╔══╝██╔════╝
██╔████╔██║██║   ██║██████╔╝   ██║   █████╗
██║╚██╔╝██║██║   ██║██╔══██╗   ██║   ██╔══╝
██║ ╚═╝ ██║╚██████╔╝██║  ██║   ██║   ███████╗
╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝   ╚═╝   ╚══════╝
          ☠ VOCÊ NÃO SOBREVIVEU ☠
{reset}""")
    print()
    digitar(f"Causa da morte: {negrito}{vermelho}{motivo_da_morte}{reset}")
    print()
    print(f"         {negrito}{vermelho}-=-=-=FIM DE JOGO=-=-=-{reset}")
    sys.exit()

def limpar_tela():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)

def digitar(texto, velocidade=0.07):
    tocar_som("teclado.mp3", volume=0.05)
    for caractere in texto:
        if caractere == "|":
            tempo = 0.4
            imprimir = ","
        elif caractere in "¨":
            tempo = 0.6
            imprimir = " "
        elif caractere in "?!.:":
            tempo = 0.6
            imprimir = caractere
        else:
            tempo = velocidade
            imprimir = caractere
        
        print(imprimir, end="", flush=True)

        sleep(tempo)
        
    print()

def exibir_titulo():
    tocar_musica("titulo.mp3")
    titulo = r"""
███████╗███████╗███╗   ██╗██████╗  █████╗     ██╗   ██╗██████╗ ██████╗  █████╗ ███╗   ██╗ █████╗
██╔════╝██╔════╝████╗  ██║██╔══██╗██╔══██╗    ██║   ██║██╔══██╗██╔══██╗██╔══██╗████╗  ██║██╔══██╗
█████╗  █████╗  ██╔██╗ ██║██║  ██║███████║    ██║   ██║██████╔╝██████╔╝███████║██╔██╗ ██║███████║
██╔══╝  ██╔══╝  ██║╚██╗██║██║  ██║██╔══██║    ██║   ██║██╔══██╗██╔══██╗██╔══██║██║╚██╗██║██╔══██║
██║     ███████╗██║ ╚████║██████╔╝██║  ██║    ╚██████╔╝██║  ██║██████╔╝██║  ██║██║ ╚████║██║  ██║
╚═╝     ╚══════╝╚═╝  ╚═══╝╚═════╝ ╚═╝  ╚═╝     ╚═════╝ ╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝

                              F E N D A   U R B A N A"""
    print(titulo)
    print(f"                  --- Pressione {verde}{negrito}ENTER{reset} para começar o seu destino ---")
    input()
    parar_musica()

def cena_01():
    tocar_musica("suspense.mp3")
    digitar("Alexsander acorda assustado¨")
    digitar("O despertador não tocou¨")
    digitar("A luz que entra pela janela não é normal¨")
    digitar(f"Quando Alex olha pela janela percebe que o céu está tingido com um {vermelho}vermelho-sangue{reset}")
    digitar("O mar parece parado, como uma imagem congelada¨")
    digitar("A atmosfera pesa como se a gravidade estivesse diferente¨")
    digitar("O atraso para a faculdade é o menor dos problemas| mas ele precisa sair.")
    digitar("Ao lado da porta, ele só tem tempo de pegar um item antes de correr:")

    print()

    digitar(f"{verde}1{reset}: Um guarda-chuva com uma haste de metal maciço.")
    digitar(f"{verde}2{reset}: Seu caderno de desenho, cheio de anotações sobre anatomia de monstros.")
    digitar(f"{verde}3{reset}: Seus fones de ouvido (para isolar o mundo no volume máximo).")

    print()
    
    while True:
        escolha = input(f"{negrito}Escolha {verde}1{reset}{negrito}, {verde}2{reset} {negrito}ou {verde}3{reset}: ")
        if escolha in ["1", "2", "3"]:
            break
        print(f"{vermelho}Opção inválida! Por favor, digite 1, 2 ou 3.{reset}")

    if escolha == "1":
        item = "guarda chuva"
    elif escolha == "2":
        item = "caderno de desenho"
    else: 
        item = "fones de ouvido"
    
    return item

def cena_02():

    digitar("O silêncio na cidade é ensurdecedor...")
    digitar("Correndo pelas ruas quase desertas")
    digitar("O asfalto à frente de Alex de repente se estilhaça para cima¨")
    digitar("Uma fenda dimensional rasga o ar, zumbindo com energia escura|")
    digitar("Dela emerge uma criatura feita de sombras sólidas¨")
    sleep(2)
    tocar_som("monster.wav")
    print("""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⠖⠉⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣀⣀⣀⣀⣀⡠⣤⣴⣾⣿⣿⣿⣿⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣶⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⣿⣿⣿⣿⣿⣿⣶⣠⣤⡤⠤⠀⠀⠀
⠀⠀⠀⠀⣠⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀
⠀⢀⣠⣼⣟⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⠀⠀⠀⠀⠀
⠈⠀⠀⠈⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢳⣄⣀⠀⠀
⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠋⠁⠀⠀⠀
⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠀⠀⠀⠀⠀⢀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣾⠿⠾⢧⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣇⠀⠀⠀⠀⠀⠀⠀⣀⣤⣯⣧⠀⠀⣀⡀⠀⠀⢹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀
⠀⠀⠀⢀⡿⠿⠟⠻⠿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡀⠀⠀⠀⠀⠀⢰⣿⠃⢿⣯⣵⡿⠿⠿⠆⠀⣨⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⢿⡭⡄⠀⠀⠀⠀
⠀⠀⢀⠂⠀⠀⠀⠀⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡄⠀⠀⠀⠀⠸⣿⣧⢸⣿⡹⣇⠀⠀⠀⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣄⣄⡀⠀⠘⣿⣗⢿⣿⣿⡀⠀⢀⣾⣿⣿⣿⣿⣿⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣴⣴⣿⣿⣾⣿⣿⣶⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⡿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣿⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠋⠀⠀⠿⠿⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⢿⡍⠉⠛⠿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⡤⠤⣤⣀⠀⠀⠀⠀⠀⢁⣴⣿⣿⣿⣿⣿⣟⡿⣿⣿⣿⠄⠀⠁⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣿⠋⠠⣤⣬⣿⣷⠛⠛⠻⣶⣿⣿⢟⣽⣿⣿⣿⣏⠀⢠⣿⣿⠦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠿⣿⣿⣿⣿⠿⠿⠿⣻⣿⠉⠉⠀⠀⠈⢿⣧⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠁⠀⠀⠀⠒⠯⠿⠖⠀⠀⠀⠀⠘⠛⠙⠛⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀""")
    sleep(2)
    digitar("Essa criatura bloqueia a avenida principal com suas garras que arranham o asfalto¨")
    digitar("Alex tem segundos para decidir por onde fugir:")

    sleep(2)
    limpar_tela()

    digitar(f"{verde}1{reset}: Entrar correndo num beco escuro à direita.")
    digitar(f"{verde}2{reset}: Descer as escadas correndo para a estação de metro abandonada.")

    print(""" ___  ,--.  __________________________/   ,   /_______
    'O---O'~
 _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _   ,--.   _ _ _ _ _
                                     ~'O---O'
 ___________________        __________________________
                   /   ,   /
""")

    while True:
        escolha = input(f"{negrito}Escolha {verde}1 {reset}{negrito}ou {verde}2{reset}: ")
        if escolha in ["1", "2"]:
            break
        else:
            print(f"{vermelho}Opção inválida! Por favor, digite 1 ou 2: {reset}")

    if escolha == "1":
        rota = "rota_beco"
    else:
        rota = "rota_metro"

    return rota

def rota_beco(item_escolhido):

    digitar("Alexsander entra no beco tropeçando nas lixeiras|")
    digitar("mas logo vê que é um beco sem saída|")
    digitar("uma grade de ferro alta e enferrujada bloqueia a passagem.")
    digitar("A criatura entra no beco logo atrás dele e abre a mandíbula")
    digitar("preparando-se para atacar!")

    print()

    digitar("O que você faz?")

    print()

    digitar(f"{verde}1{reset}: Tentar escalar a grade desesperadamente.")
    digitar(f"{verde}2{reset}: Virar e tentar enfrentar a criatura.")

    print()

    while True:
        escolha = input(f"{negrito}Escolha {verde}1 {reset}{negrito}ou {verde}2{reset}: ")
        if escolha in ["1", "2"]:
            break
        else:
            print(f"{vermelho}Opção inválida! Por favor, digite 1 ou 2: {reset}")

    limpar_tela()

    if escolha == "1":
        tocar_som("monster.wav")
        digitar(f"{negrito}A criatura solta um grito sônico ensurdecedor que paralisa qualquer um de medo.{reset}")
        print()
        if item_escolhido == "fones de ouvido":
            digitar("O som no volume máximo abafa o grito|")
            digitar("Alex ignora a paralisia, escala a grade com agilidade")
            digitar("e pula para o outro lado em segurança.")
        else:
            digitar("Alex trava de pavor com o grito. A criatura o alcança e o puxa para a fenda...")
            morte("Morto pelo pavor")
    else:
        if item_escolhido == "guarda chuva":
            digitar("Alex abre o guarda-chuva bruscamente no rosto da fera")
            digitar("e atinge seu olho com a ponta de metal.")
            digitar("A criatura urra de dor, dando tempo de sobra para ele escalar.")
        else:
            digitar("Sem uma arma física, a criatura simplesmente o derruba com um golpe.")
            morte("Falta de equipamento de defesa")
    input(f"       --- Pressione {verde}{negrito}ENTER{reset} para continuar ---")

def rota_metro(item_escolhido):
    digitar("Alexsander desce os degraus de dois em dois¨")
    digitar("a estação está em um breu total,")
    digitar("apenas com uma lâmpada piscando no fim do corredor.")
    digitar("O som de garras rastejando pelo teto indica que ele não está sozinho|")
    digitar("pequenas criaturas espreitam na escuridão.")

    print()

    digitar("O que você faz?")

    print()

    digitar(f"{verde}1{reset}: Ligar a lanterna do celular e correr.")
    digitar(f"{verde}2{reset}: Ir com calma, tentando ser furtivo pela escuridão.")

    print()

    while True:
        escolha = input(f"{negrito}Escolha {verde}1 {reset}{negrito}ou {verde}2{reset}: ")
        if escolha in ["1", "2"]:
            break
        else:
            print(f"{vermelho}Opção inválida! Por favor, digite 1 ou 2: {reset}")

    print()
    limpar_tela()

    if escolha == "1":
        digitar("A luz forte cega Alex momentaneamente,")
        digitar("mas revela dezenas de criaturas no teto, que saltam todas de uma vez em direção à luz.")

        morte("Devorado pelas sombras")
    else:
        if item_escolhido == "fones de ouvido":
            digitar("Focado na música, ele não escuta a criatura")
            digitar("que cai do teto silenciosamente bem na sua frente.")
            morte("Desatenção fatal")

        elif item_escolhido == "caderno de desenho":
            digitar("Ele sente a presença de uma criatura bloqueando a saída.")
            digitar("Lembrando-se de como essas bestas funcionam em seus desenhos,")
            digitar("ele arranca uma folha, amassa e joga na direção oposta.")
            digitar("A criatura corre atrás do som e Alex escapa.")
            input(f"       --- Pressione {verde}{negrito}ENTER{reset} para continuar ---")
        
        else:
            digitar("O metal do guarda-chuva bate no chão e faz um eco enorme.")
            digitar("As criaturas começam a descer. Num ato de reflexo,")
            digitar("ele atira o guarda-chuva contra a única lâmpada acesa")
            digitar("estourando-a. No breu e na confusão elétrica, ele consegue despistá-las.")
            input(f"       --- Pressione {verde}{negrito}ENTER{reset} para continuar ---")

def cena_final(item_escolhido):
    digitar("Alexsander finalmente vê os muros da faculdade.")
    digitar("Ele corre em direção ao portão principal até que de repente|")
    digitar("a criatura gigante da encruzilhada salta de um prédio")
    digitar("e aterrissa bem na sua frente e dá o bote final...")
    digitar("Sem ter para onde correr, o instinto de sobrevivência assume o controle.")

    if item_escolhido == "fones de ouvido":
        print()
        digitar("No ritmo da batida da música")
        digitar("Alexsander desvia do golpe da criatura no último milissegundo,")
        digitar("deslizando pelo chão e passando por baixo das garras.")
    elif item_escolhido =="guarda chuva":
        print()
        digitar("Ele usa o metal retorcido para travar a mandíbula")
        digitar("da fera tempo suficiente para rolar para o lado.")
    else:
        print()
        digitar("Copiando a pose de esquiva de um dos seus heróis desenhados,")
        digitar("ele antecipa perfeitamente o bote da fera e se joga para a frente.")
    
    print()

    digitar("Alex cruza o limite do portão e cai exausto no pátio.")
    digitar("Imediatamente, a criatura tromba em uma barreira invisível de energia que cerca o campus.")
    digitar(f"Ela urra, desiste e recua para as sombras. O céu {vermelho}avermelhado{reset} parece não")
    digitar("conseguir invadir o espaço aéreo da instituição.")
    print("""
                             ^
                _______     ^^^
               |xxxxxxx|  _^^^^^_
               |xxxxxxx| | [][]  |
            ______xxxxx| |[][][] |
           |++++++|xxxx| | [][][]|      Univassouras
           |++++++|xxxx| |[][][] |
           |++++++|_________ [][]|
           |++++++|=|=|=|=|=| [] |
           |++++++|=|=|=|=|=|[][]|
___________|++HH++|  _HHHH__|   _________   _________  _________
         _______________   ______________      ______________
__________________  ___________    __________________    ____________
""")

    print()

    digitar("Ainda recuperando o fôlego, Alex levanta a cabeça e")
    digitar("vê os outros membros do grupo perto da entrada principal")
    digitar("do prédio. Um colega se aproxima, com os olhos arregalados,")
    digitar("segurando seu próprio equipamento improvisado, e diz:")

    print()

    digitar('"Cara... você não vai acreditar no que eu tive que enfrentar pra conseguir chegar aqui hoje."')

    print()

    limpar_tela()
    tocar_som("win.wav")
    print(f"""{verde}{negrito}
██╗   ██╗██╗████████╗ ██████╗ ██████╗ ██╗ █████╗  ██╗
██║   ██║██║╚══██╔══╝██╔═══██╗██╔══██╗██║██╔══██╗ ██║
██║   ██║██║   ██║   ██║   ██║██████╔╝██║███████║ ██║
╚██╗ ██╔╝██║   ██║   ██║   ██║██╔══██╗██║██╔══██║ ╚═╝
 ╚████╔╝ ██║   ██║   ╚██████╔╝██║  ██║██║██║  ██║ ██╗
  ╚═══╝  ╚═╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝╚═╝╚═╝  ╚═╝ ╚═╝
          🏆 SOBREVIVENTE DA FENDA 🏆
{reset}""")
    input(f"      Pressione {verde}ENTER{reset} para encerrar")
    sys.exit()

def iniciar_jogo():

    verificar_pygame()
    exibir_titulo()
    limpar_tela()

    item = cena_01()
    limpar_tela()

    rota_escolhida = cena_02()
    limpar_tela()

    if rota_escolhida == "rota_beco":
        rota_beco(item)
    else:
        rota_metro(item)
    limpar_tela()

    cena_final(item)

iniciar_jogo()
