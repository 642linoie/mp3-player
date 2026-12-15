from PIL import Image
import tkinter as tk
import pygame

pygame.init()
pygame.mixer.music.load("Ariana Grande – Santa Tell Me.mp3")
pygame.mixer.music.play()
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)
    
window = tk.Tk()
window.geometry("600x600")
tk.Label(window, text = "Top", bg = "lightblue").pack(fill="x")
tk.Label(window, text = "Middle", bg = "lightgreen").pack(fill="both", expand = True)
tk.Label(window, text = "Bottom", bg = "lightpink").pack(fill="x")
