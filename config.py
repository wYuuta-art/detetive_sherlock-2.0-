import pygame

pygame.init()

#CONFIG
LARGURA = 900
ALTURA = 700
TAM = 75

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Detetive Sherlock")

fonte = pygame.font.SysFont(None, 20)

BRANCO = (255,255,255)
PRETO = (0,0,0)
AZUL = (0,0,255)
VERDE = (0,200,0)