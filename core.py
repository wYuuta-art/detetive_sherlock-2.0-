import pygame
import random
from config import *

dialogo = None
tempo_dialogo = 0
DURACAO_DIALOGO = 5000
livro_pistas = []
player_atual = 0
movimentos_restantes = 0
dialogos_possiveis = [

[
"Sherlock: Algo está fora do lugar.",
"Watson: Também percebi.",
"Sherlock: Anote isso."
],

[
"Watson: Este lugar parece suspeito.",
"Sherlock: Nada é coincidência.",
"Watson: Vou ficar atento."
],

[
"Sherlock: O suspeito passou por aqui.",
"Watson: Tem alguma prova?",
"Sherlock: Ainda não."
],


[
"Sherlock: Estamos perto da verdade.",
"Watson: Finalmente.",
"Sherlock: Continue investigando."
],

[
"Watson: Isso não faz sentido.",
"Sherlock: Então é importante.",
"Watson: Boa observação."
],


[
"Watson: Alguém esteve aqui recentemente.",
"Sherlock: Observe os detalhes.",
"Watson: Certo."
],

[
"Sherlock: O culpado cometeu um erro.",
"Watson: Qual?",
"Sherlock: Ainda vou descobrir."
],

[
"Watson: Essa pista é confusa.",
"Sherlock: Toda confusão esconde algo.",
"Watson: Entendi."
]

]
#MAPA
mapa = [
["sherlock","rua","rua","farmacia","rua","rua","bar","rua","rua","teatro","rua","rua"],
["rua","rua","rua","rua","rua","rua","rua","rua","rua","rua","rua","rua"],
["rua","parque","rua","rua","rua","museu","rua","rua","rua","rua","livraria","rua"],
["rua","rua","rua","rua","rua","rua","rua","rua","rua","rua","rua","rua"],
["rua","rua","chaveiro","rua","rua","rua","charutaria","rua","rua","rua","rua","rua"],
["rua","rua","rua","rua","delegacia","rua","rua","rua","rua","rua","rua","banco"],
["rua","barcos","rua","rua","rua","rua","rua","rua","hotel","rua","rua","rua"]
]
#|CASOS

caso1 = {
"nome":"Morte no Hotel",

"contexto":[
"Hoje pela manhã, Edward Halls foi",
"encontrado morto em um quarto de",
"hotel no centro de Londres.",
"",
"A porta estava trancada por dentro",
"e não havia sinais de arrombamento.",
"",
"Sobre a mesa, havia uma xícara de chá",
"ainda pela metade.",
"",
"Arthur Miller, gerente do hotel, disse",
"que Edward havia reclamado do serviço",
"na noite anterior.",
"",
"A camareira Julia Watson afirmou ter",
"visto Arthur subindo para o andar do",
"quarto pouco antes da morte.",
"",
"O médico Henry Collins declarou que",
"não havia ferimentos aparentes no corpo.",
"",
"O inspetor Lestrade chamou Sherlock",
"Holmes para ajudar na investigação.",
"",
"A Scotland Yard quer saber:",
"",
"a) quem matou;",
"b) com qual arma;",
"c) local onde ocorreu."
],
"assassino":"gerente",
"arma":"veneno",
"local":"hotel",

"pistas":[
{"local":"farmacia","texto":"Alguém comprou veneno.","tipo":"verdadeira"},
{"local":"hotel","texto":"A vítima discutiu com o gerente.","tipo":"verdadeira"},
{"local":"livraria","texto":"Carta falando de encontro no hotel.","tipo":"verdadeira"},
{"local":"bar","texto":"A vítima parecia com medo.","tipo":"verdadeira"},
{"local":"chaveiro","texto":"Uma chave foi copiada.","tipo":"verdadeira"},
{"local":"charutaria","texto":"O gerente esteve aqui.","tipo":"verdadeira"},
{"local":"museu","texto":"O gerente foi visto perto do hotel.","tipo":"verdadeira"},

{"local":"teatro","texto":"Um homem estranho foi visto.","tipo":"falsa"},
{"local":"parque","texto":"Pegadas grandes no chão.","tipo":"falsa"},
{"local":"barcos","texto":"Alguém fugiu de barco.","tipo":"falsa"},
{"local":"livraria","texto":"Livro fala de faca.","tipo":"falsa"},
{"local":"delegacia","texto":"Uma mulher correndo.","tipo":"falsa"},

{"local":"parque","texto":"Crianças brincando.","tipo":"inutil"},
{"local":"museu","texto":"Museu fechado.","tipo":"inutil"},
{"local":"charutaria","texto":"Tempo estranho hoje.","tipo":"inutil"},
]
}

caso2 = { "nome": "O caso do cuco desaparecido",
"contexto":[
"Hoje cedo, uma garçonete foi encontrada morta, por",
"estrangulamento, em seu quarto, que fica em cima",
"do bar onde trabalhava.",
"",
"Uma de suas mãos segurava uma moeda de ouro, e,",
"no cesto de papéis, havia uma caixa vazia de",
"meias de náilon.",
"",
"O inspetor Lestrade também percebeu que o",
"relógio cuco estava quebrado, e o pássaro",
"mecânico tinha sido arrancado.",
"",
"Martin Toshfeld, o barman, diz que viu um",
"homem barbudo, vestindo um sobretudo cinza,",
"entrando no quarto da moça.",
"",
"Por acaso, um dos auxiliares de Lestrade",
"encontrou um casaco cinza e uma barba postiça",
"numa lata de lixo ao lado da casa de",
"Bertram Luxwell, na alameda do parque.",
"",
"Constance Luxwell, mulher dele, afirma que",
"o casaco e a barba não estavam lá quando",
"ela saiu para passear com seu cãozinho Pitch,",
"da raça cocker, e aproveitou para pôr o lixo",
"para fora.",
"",
"Ainda nesta manhã, o marinheiro Lars",
"Fiecksson Borg, namorado da garçonete,",
"foi encontrado caído, bêbado, no beco",
"atrás do bar, sem a gravata do fardamento.",
"",
"Lars alega não se lembrar de nada do que",
"aconteceu depois que, na noite passada,",
"teria tropeçado num cocker o qual, segundo",
"ele, corria pra lá e pra cá, solto no beco.",
"",
"A Scotland Yard quer saber:",
"",
"a) quem matou a garçonete;",
"b) com que arma;",
"c) motivo."
],
"assassino":"Constance",
"arma":"coleira",
"motivo":"Amante do marido",

"pistas":[

{"local":"hotel","texto":"Pista do assassino (I): Aquilo que nao varia.","tipo":"verdadeira"},
{"local":"charutaria","texto":"Pista do assassino (II): Claridade.","tipo":"verdadeira"},
{"local":"bar","texto":"Beltran sempre era atendido pela mesma garçonete.","tipo":"verdadeira"},
{"local":"livraria","texto":"Pista do assassino e do motivo: Um pequeno passarinho contou tudo para ela.","tipo":"verdadeira"},
{"local":"delegacia","texto":"O legista encontrou duas pulgas mortas no pescoço da vitima.","tipo":"verdadeira"},
{"local":"parque","texto":"Pista da arma (II): Usado para passear.","tipo":"verdadeira"},

{"local":"chaveiro","texto":"Martin comprou um relogio cuco recentemente no exterior.","tipo":"falsa"},
{"local":"barcos","texto":"Pista da arma (I): Desloca-se velozmente.","tipo":"falsa"},
{"local":"teatro","texto":"Beltran aparenta ser um bom marido.","tipo":"falsa"},

{"local":"farmacia","texto":"Pista do assassino (III): Sabor amargo","tipo":"inutil"},
{"local":"museu","texto":"O assassino trabalha em uma radio.","tipo":"inutil"},
{"local":"banco","texto":"[SEM PISTA]","tipo":"inutil"},
]
}

caso3 = { 'nome': "O caso do assassinato musical",
"contexto":[
"O quarteto de cordas do pianista William Minor",
"era a sensação musical em Londres, e Holmes e",
"Watson conseguiram lugares na primeira fila",
"do teatro.",
"",
"Bem no meio do último número, uma composição",
"intitulada Goodbye, Dolly, William foi",
"atingido mortalmente por uma flecha, que",
"lhe atravessou o coração.",
"",
"Imediatamente, a Scotland Yard interditou",
"o teatro e passou a interrogar os outros músicos do quarteto:",
"Beatrice Flatty, a violoncelista;",
"Jeffresus T. Nydow, o harpista;",
"e Heidi Minor, violinista e esposa de William.",
"",
"Também foram interrogados o major",
"G. B. Molls, dono do teatro,",
"e Octavia Scala, patrocinadora do evento.",
"",
"O inspetor Lestrade coçou a cabeça,",
"confuso, quando se aproximou de Holmes:",
"",
"- Temos a flecha assassina, porém",
"o arco não está em parte alguma!",
"",
"- Se vocês não conseguem achar um arco",
"num concerto de cordas - replicou Holmes",
"com impaciência -, é porque olham, olham,",
"mas não enxergam nada!",
"",
"Holmes observou ainda que, quando",
"William Minor estava agonizando,",
"tocou várias vezes a mesma nota",
"no teclado já ensanguentado.",
"",
"Sendo Holmes também músico, pôde",
"reconhecê-la: era um mi bemol.",
"",
"Novamente, Holmes ajudaria a",
"Scotland Yard a descobrir:",
"",
"a) o assassino;",
"b) o motivo;",
"c) a arma."
],
"assassino":"harpista",
"arma":"corda da harpa",
"motivo":"composicao roubada",

"pistas":[

{"local":"farmacia","texto":"'Goodbye, Dolly' foi originalmente escrito por Jeffresus T. Nydow.","tipo":"verdadeira"},
{"local":"teatro","texto":"Pista do motivo (parte 3): Furto.","tipo":"verdadeira"},
{"local":"banco","texto":"Octavia Scala vinha sendo chantageada por William Minor.","tipo":"verdadeira"},
{"local":"barcos","texto":"William Minor estava deixando sua esposa para viver com Beatrice Flatty.","tipo":"verdadeira"},
{"local":"charutaria","texto":"Pista da arma (parte 2): O instrumento favorito de Jeffreus.","tipo":"verdadeira"},
{"local":"bar","texto":"Pista do motivo (parte 2): Conjunto de politicos contrarios ao governo.","tipo":"verdadeira"},
{"local":"livraria","texto":"Pista do motivo (parte 1): Adquirir (so a primeira silaba).","tipo":"verdadeira"},

{"local":"parque","texto":"Pista do assassino (parte 1): Grupo de esposas do sultao.","tipo":"falsa"},
{"local":"delegacia","texto":"Pista do motivo (parte 2): A musica favorita da vitima","tipo":"falsa"},

{"local":"chaveiro","texto":"O major B. Molis foi visto conversando com um notorio incendiario.","tipo":"inutil"},
{"local":"museu","texto":"A flecha foi obtida em uma exposicao de historia inglesa no museu.","tipo":"inutil"},
{"local":"hotel","texto":"No piano, um mi bemol é o mesmo que um re sustenido.","tipo":"inutil"},

]
}
players = None
caso = None

def fechar_dialogo():
    global dialogo
    dialogo = None

def inicial_dialogo(linhas):
    global dialogo, tempo_dialogo
    dialogo = linhas
    tempo_dialogo = pygame.time.get_ticks()

def atualizar_dialogo():
    global dialogo

    if dialogo is not None:
        if pygame.time.get_ticks() - tempo_dialogo > DURACAO_DIALOGO:
            dialogo = None

def init(p, c):
    global players, caso
    players = p
    caso = c

def rolar_dado():
    global movimentos_restantes

    if movimentos_restantes == 0:
        movimentos_restantes = jogar_dado()

def menu():
    while True:
        tela.fill((10,10,10))

        titulo = pygame.font.SysFont(None, 50).render("Detetive: Sherlock Holmes", True, BRANCO)

        # BOTÕES
        botao1 = pygame.Rect(LARGURA//2 - 120, 290, 240, 30) #X,Y, larg, alt
        botao2 = pygame.Rect(LARGURA//2 - 120, 330, 240, 30)
        botao3 = pygame.Rect(LARGURA//2 - 120, 370, 240, 30)

        pygame.draw.rect(tela, (40,40,120), botao1)
        pygame.draw.rect(tela, (40,120,40), botao2) #AONDE COR O QUE
        pygame.draw.rect(tela, (120,40,40), botao3)

        pygame.draw.rect(tela, BRANCO, botao1, 2)
        pygame.draw.rect(tela, BRANCO, botao2, 2)
        pygame.draw.rect(tela, BRANCO, botao3, 2)

        op1 = fonte.render("1 - Um jogador", True, BRANCO)
        op2 = fonte.render("2 - Dois jogadores", True, BRANCO)
        op3 = fonte.render("ESC - Sair", True, BRANCO)

        tela.blit(titulo, (LARGURA//2 - 200, 150))
        tela.blit(op1, (LARGURA//2 - 100, 295))
        tela.blit(op2, (LARGURA//2 - 100, 335))
        tela.blit(op3, (LARGURA//2 - 100, 375))

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                exit()

            if e.type == pygame.KEYDOWN: #CLICK
                if e.key == pygame.K_1:
                    return 1
                if e.key == pygame.K_2:
                    return 2
                if e.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()

def escolher_caso():
    while True:
        tela.fill((15,15,15))

        titulo = pygame.font.SysFont(None, 50).render("Escolha o Caso", True, BRANCO)

        # BOTÕES BRANCOS
        botao1 = pygame.Rect(LARGURA//2 - 120, 290, 240, 30)
        botao2 = pygame.Rect(LARGURA//2 - 120, 330, 240, 30)
        botao3 = pygame.Rect(LARGURA//2 - 120, 370, 240, 30)

        pygame.draw.rect(tela, (220,220,220), botao1)
        pygame.draw.rect(tela, (220,220,220), botao2)
        pygame.draw.rect(tela, (220,220,220), botao3)

        pygame.draw.rect(tela, PRETO, botao1, 2)
        pygame.draw.rect(tela, PRETO, botao2, 2)
        pygame.draw.rect(tela, PRETO, botao3, 2)

        op1 = fonte.render("1 - Morte no Hotel (fácil)", True, PRETO)
        op2 = fonte.render("2 - Cuco Desaparecido (médio)", True, PRETO)
        op3 = fonte.render("3 - Assassinato Musical (dificil)", True, PRETO)

        tela.blit(titulo, (LARGURA//2 - 150, 180))
        tela.blit(op1, (LARGURA//2 - 90, 295))
        tela.blit(op2, (LARGURA//2 - 90, 335))
        tela.blit(op3, (LARGURA//2 - 90, 375))

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                exit()

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_1:
                    return 1
                if e.key == pygame.K_2:
                    return 2
                if e.key == pygame.K_3:
                    return 3
def tela_contexto():
    esperando = True

    while esperando:
        tela.fill((10,10,10))

        titulo = pygame.font.SysFont(None, 40).render(caso["nome"], True, BRANCO)
        tela.blit(titulo, (50, 40))

        linhas = caso["contexto"]
        metade = len(linhas) // 2

        y_esq = 100
        y_dir = 100

        # coluna esquerda
        for linha in linhas[:metade]:
            txt = fonte.render(linha, True, BRANCO)
            tela.blit(txt, (50, y_esq))
            y_esq += 25

        # coluna direita
        for linha in linhas[metade:]:
            txt = fonte.render(linha, True, BRANCO)
            tela.blit(txt, (450, y_dir))  # posição direita
            y_dir += 25

        aviso = fonte.render("Pressione C para continuar", True, BRANCO)
        tela.blit(aviso, (50, ALTURA-40))

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                exit()

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_c:
                    esperando = False

def jogar_dado():
    return random.randint(1,6)

def procurar_pistas(local):
    pistas_local = []

    for p in caso["pistas"]:
        if p["local"] == local:
            pistas_local.append(p)

    return pistas_local

def obter_pista(local):
    global dialogo, tempo_dialogo

    pistas_local = procurar_pistas(local)

    if pistas_local:
        pista = random.choice(pistas_local)

        if pista["texto"] not in livro_pistas:
            livro_pistas.append(pista["texto"])

            dialogo = [
                "Pista adquirida!",
                "Abra o livro de pistas (L)",
                "para ver o que descobriu."
            ]

            tempo_dialogo = pygame.time.get_ticks()


def posicao_valida(nx, ny):
    return 0 <= nx < len(mapa[0]) and 0 <= ny < len(mapa)

def mover(dx, dy):
    global movimentos_restantes, player_atual

    if movimentos_restantes <= 0:
        return

    player = players[player_atual]

    nx = player["x"] + dx
    ny = player["y"] + dy

    if posicao_valida(nx, ny):
        player["x"] = nx
        player["y"] = ny
        movimentos_restantes -= 1

        local = mapa[ny][nx]
        print(player["nome"], "foi para:", local)

        # SE ENTROU EM LOCAL PARA
        if local != "rua" and local != "sherlock":
            obter_pista(local)
            movimentos_restantes = 0

    if movimentos_restantes == 0:
        proximo_turno()
    verificar_encontro()

def proximo_turno():
    global player_atual
    player_atual = (player_atual + 1) % len(players)
    return players[player_atual]["nome"]

def desenhar_mapa():
    for y in range(len(mapa)):
        for x in range(len(mapa[y])):

            rect = pygame.Rect(x*TAM,y*TAM,TAM,TAM)
            local = mapa[y][x]

            if local == "rua":
                pygame.draw.rect(tela, (50,50,50), rect)
            else:
                pygame.draw.rect(tela, (0,150,0), rect)

                texto = fonte.render(local, True, PRETO)
                tela.blit(texto,(x*TAM+5,y*TAM+5))

            pygame.draw.rect(tela, BRANCO, rect, 1)


def desenhar_player():
        if len(players) < 2:
            p1=players[0]
            for p in players:
                pygame.draw.circle(
                    tela,
                    p["cor"],
                    (p["x"] * TAM + TAM // 2, p["y"] * TAM + TAM // 2),
                    15
                )
            return
        p1 = players[0]
        p2 = players[1]

        # se estiverem no mesmo quadrado
        if p1["x"] == p2["x"] and p1["y"] == p2["y"]:

            # sherlock esquerda
            pygame.draw.circle(
                tela,
                p1["cor"],
                (p1["x"] * TAM + TAM // 2 - 15, p1["y"] * TAM + TAM // 2),
                15
            )

            # watson direita
            pygame.draw.circle(
                tela,
                p2["cor"],
                (p2["x"] * TAM + TAM // 2 + 15, p2["y"] * TAM + TAM // 2),
                15
            )

        else:
            # normal
            for p in players:
                pygame.draw.circle(
                    tela,
                    p["cor"],
                    (p["x"] * TAM + TAM // 2, p["y"] * TAM + TAM // 2),
                    15
                )

def desenhar_dialogo():
    if dialogo is None:
        return

    caixa = pygame.Rect(310, ALTURA-160, LARGURA-360, 100)
    pygame.draw.rect(tela, (20,20,20), caixa)
    pygame.draw.rect(tela, BRANCO, caixa, 2)

    y = ALTURA-140
    for linha in dialogo:
        texto = fonte.render(linha, True, BRANCO)
        tela.blit(texto, (320, y))
        y += 25

def desenhar_ui():
    # fundo painel
    painel = pygame.Rect(0, ALTURA-40, LARGURA, 40)
    pygame.draw.rect(tela, (30,30,30), painel)

    # turno atual
    turno = fonte.render(f"Turno: {players[player_atual]['nome']}", True, BRANCO)
    tela.blit(turno, (10, ALTURA-30))

    # dado
    dado = fonte.render(f"Dado: {movimentos_restantes}", True, BRANCO)
    tela.blit(dado, (200, ALTURA-30))

    # botão rolar dado
    botao = pygame.Rect(LARGURA-220, ALTURA-35, 200, 25)
    pygame.draw.rect(tela, (50,50,120), botao)
    pygame.draw.rect(tela, BRANCO, botao, 2)

    texto = fonte.render("ESPAÇO - ROLAR DADO", True, BRANCO)
    tela.blit(texto, (LARGURA-210, ALTURA-30))

def tela_livro():
    vendo = True
    while vendo:
        tela.fill((20,20,20))

        titulo = pygame.font.SysFont(None, 40).render("Livro de Pistas", True, BRANCO)
        tela.blit(titulo, (50, 30))

        y = 100
        for pista in livro_pistas:
            txt = fonte.render("- " + pista, True, BRANCO)
            tela.blit(txt, (50, y))
            y += 25

        aviso = fonte.render("Pressione C para voltar", True, BRANCO)
        tela.blit(aviso, (50, ALTURA-40))

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                exit()

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_c:
                    vendo = False

def tela_resultado(acertou):

    mostrando = True

    while mostrando:
        tela.fill((10,10,10))

        if acertou:
            texto = "VOCE SOLUCIONOU O CASO!"
            cor = (0,200,0)
        else:
            texto = "VOCE NAO CONSEGUIU SOLUCIONAR"
            cor = (200,0,0)

        fonte_grande = pygame.font.SysFont(None, 50)
        msg = fonte_grande.render(texto, True, cor)

        tela.blit(msg, (150, ALTURA//2 - 20))

        dica1 = fonte.render("ENTER - continuar", True, BRANCO)
        tela.blit(dica1, (220, ALTURA//2 + 40))

        dica2 = fonte.render("ESC - sair do jogo", True, BRANCO)
        tela.blit(dica2, (220, ALTURA//2 + 70))

        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                exit()

            if e.type == pygame.KEYDOWN:

                if e.key == pygame.K_RETURN:
                    mostrando = False

                if e.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()

def tela_acusacao():
    acusando = True
    campo_ativo = 0

    texto_assassino = ""
    texto_arma = ""
    texto_local = ""
    texto_motivo = ""

    aviso_faltando = ""  # mensagem para campos vazios

    # quantos campos existem
    total_campos = 2
    if "local" in caso:
        total_campos += 1
    if "motivo" in caso:
        total_campos += 1

    while acusando:
        tela.fill((30,10,10))

        titulo = pygame.font.SysFont(None, 40).render("Tela de Acusação", True, BRANCO)
        tela.blit(titulo, (50, 30))

        # exibe aviso se algum campo está faltando
        if aviso_faltando:
            aviso_txt = fonte.render(aviso_faltando, True, (255,100,100))
            tela.blit(aviso_txt, (50, 80))

        y = 120
        # ASSASSINO
        tela.blit(fonte.render("Assassino:", True, BRANCO), (50, y-20))
        pygame.draw.rect(tela, BRANCO, (50, y, 300, 35), 2)
        tela.blit(fonte.render(texto_assassino, True, BRANCO), (60, y+8))
        y += 70

        # ARMA
        tela.blit(fonte.render("Arma:", True, BRANCO), (50, y-20))
        pygame.draw.rect(tela, BRANCO, (50, y, 300, 35), 2)
        tela.blit(fonte.render(texto_arma, True, BRANCO), (60, y+8))
        y += 70

        # LOCAL
        if "local" in caso:
            tela.blit(fonte.render("Local:", True, BRANCO), (50, y-20))
            pygame.draw.rect(tela, BRANCO, (50, y, 300, 35), 2)
            tela.blit(fonte.render(texto_local, True, BRANCO), (60, y+8))
            y += 70

        # MOTIVO
        if "motivo" in caso:
            tela.blit(fonte.render("Motivo:", True, BRANCO), (50, y-20))
            pygame.draw.rect(tela, BRANCO, (50, y, 300, 35), 2)
            tela.blit(fonte.render(texto_motivo, True, BRANCO), (60, y+8))
            y += 70

        info = fonte.render("Aperte TAB para mudar a aba", True, BRANCO)
        tela.blit(info, (50, ALTURA - 40))
        pygame.display.update()

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                exit()

            if e.type == pygame.KEYDOWN:

                if e.key == pygame.K_TAB:
                    campo_ativo += 1
                    if campo_ativo >= total_campos:
                        campo_ativo = 0

                elif e.key == pygame.K_BACKSPACE:
                    if campo_ativo == 0:
                        texto_assassino = texto_assassino[:-1]
                    elif campo_ativo == 1:
                        texto_arma = texto_arma[:-1]
                    elif campo_ativo == 2 and "local" in caso:
                        texto_local = texto_local[:-1]
                    elif campo_ativo == 2 and "motivo" in caso and "local" not in caso:
                        texto_motivo = texto_motivo[:-1]
                    elif campo_ativo == 3:
                        texto_motivo = texto_motivo[:-1]

                elif e.key == pygame.K_RETURN:
                    # verifica campos vazios
                    campos_faltando = []
                    if not texto_assassino.strip():
                        campos_faltando.append("Assassino")
                    if not texto_arma.strip():
                        campos_faltando.append("Arma")
                    if "local" in caso and not texto_local.strip():
                        campos_faltando.append("Local")
                    if "motivo" in caso and not texto_motivo.strip():
                        campos_faltando.append("Motivo")

                    if campos_faltando:
                        aviso_faltando = "Preencha: " + ", ".join(campos_faltando)
                    else:
                        acusar(texto_assassino, texto_arma, texto_local, texto_motivo)
                        acusando = False
                        aviso_faltando = ""

                else:
                    if campo_ativo == 0:
                        texto_assassino += e.unicode
                    elif campo_ativo == 1:
                        texto_arma += e.unicode
                    elif campo_ativo == 2 and "local" in caso:
                        texto_local += e.unicode
                    elif campo_ativo == 2 and "motivo" in caso and "local" not in caso:
                        texto_motivo += e.unicode
                    elif campo_ativo == 3:
                        texto_motivo += e.unicode

def acusar(a, b, c, d):

    a = a.strip().lower()
    b = b.strip().lower()
    c = c.strip().lower()
    d = d.strip().lower()

    acertou = False

    if "local" in caso and "motivo" in caso:
        if (a,b,c,d) == (
            caso["assassino"].lower().strip(),
            caso["arma"].lower().strip(),
            caso["local"].lower().strip(),
            caso["motivo"].lower().strip()
        ):
            acertou = True

    elif "local" in caso:
        if (a,b,c) == (
            caso["assassino"].lower().strip(),
            caso["arma"].lower().strip(),
            caso["local"].lower().strip(),
        ):
            acertou = True

    elif "motivo" in caso:
        if (a,b,d) == (
            caso["assassino"].lower().strip(),
            caso["arma"].lower().strip(),
            caso["motivo"].lower().strip(),
        ):
            acertou = True

    tela_resultado(acertou)

def verificar_encontro():
    global dialogo, tempo_dialogo

    if len(players) < 2:
        return

    p1 = players[0]
    p2 = players[1]

    # se estiverem no mesmo quadrado e não há diálogo ativo
    if p1["x"] == p2["x"] and p1["y"] == p2["y"]:
        if dialogo is None:
            dialogo = random.choice(dialogos_possiveis)
            tempo_dialogo = pygame.time.get_ticks()  # reinicia o tempo do diálogo

