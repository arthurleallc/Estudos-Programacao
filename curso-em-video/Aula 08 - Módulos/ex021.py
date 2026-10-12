# Tocando um MP3

import pygame
pygame.init()
pygame.mixer.music.load("arquivo.MP3")
pygame.mixer.music.play()

input("Pressione enter para fechar")
