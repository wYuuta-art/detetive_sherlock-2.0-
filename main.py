from core import *
from config import *
import pygame
import random

pygame.init()

#JOGADORES
qtd_jogadores = menu()

if qtd_jogadores == 1:
    players = [
        {"x":0,"y":0,"cor":(0,0,255),"nome":"Sherlock"}
    ]

else:
    players = [
        {"x":0,"y":0,"cor":(0,0,255),"nome":"Sherlock"},
        {"x":0,"y":0,"cor":(255,0,0),"nome":"Watson"}
    ]
numero_caso = escolher_caso()

if numero_caso == 1:
    caso = caso1

elif numero_caso == 2:
    caso = caso2

elif numero_caso == 3:
    caso = caso3

init(players,caso)
tela_contexto()

#loop principal
rodando = True


# diálogo inicial
if len(players) == 1:
    inicial_dialogo( [
        "Sherlock: Hora de investigar mais um caso.",
        "Sherlock: Que pena que o Watson não veio ajudar.",
        "Sherlock: Terei que resolver isso sozinho."
    ])
else:
    inicial_dialogo( [
        "Sherlock: Temos um novo caso.",
        "Watson: Por onde começamos?",
        "Sherlock: Vamos investigar a cidade."
    ])

tempo_dialogo = pygame.time.get_ticks()
print("Pressione ESPAÇO para jogar o dado")
print("L = ver pistas | F = acusar")

botao_livro = pygame.Rect(20, ALTURA - 120, 140, 40)
botao_acusar = pygame.Rect(180, ALTURA - 120, 120, 40)

while rodando:
    tela.fill(PRETO)

    for e in pygame.event.get():

        if e.type == pygame.QUIT:
            rodando = False

        if e.type == pygame.KEYDOWN:

            if e.key == pygame.K_RETURN:
                fechar_dialogo()

            if e.key == pygame.K_SPACE:
                rolar_dado()

            if e.key == pygame.K_RIGHT:
                mover(1, 0)

            if e.key == pygame.K_LEFT:
                mover(-1, 0)

            if e.key == pygame.K_UP:
                mover(0, -1)

            if e.key == pygame.K_DOWN:
                mover(0, 1)

            if e.key == pygame.K_l:
                tela_livro()

            if e.key == pygame.K_c:
                tela_contexto()

            if e.key == pygame.K_f:
                tela_acusacao()

        if e.type == pygame.MOUSEBUTTONDOWN:

            if botao_livro.collidepoint(e.pos):

                tela_livro()

            if botao_acusar.collidepoint(e.pos):

                tela_acusacao()

    atualizar_dialogo()

    desenhar_mapa()
    desenhar_player()
    pygame.draw.rect(tela, (60, 60, 60), botao_livro)
    tela.blit(fonte.render("Livro de Pistas", True, BRANCO), (30, ALTURA - 110))

    pygame.draw.rect(tela, (90, 40, 40), botao_acusar)
    tela.blit(fonte.render("Acusar", True, BRANCO), (200, ALTURA - 110))

    txt = fonte.render("Pressione C para ver o contexto", True, BRANCO)
    tela.blit(txt, (20, 530))

    desenhar_dialogo()
    desenhar_ui()

    pygame.display.update()