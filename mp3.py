from PIL import Image
import tkinter as tk
pygame.init()
import pygame

pygame.mixer.music.load()
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
