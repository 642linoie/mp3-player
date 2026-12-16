from PIL import Image
import tkinter as tk
import pygame
def music_player():
    pygame.init()
    choice = input("what song would you like to play? here are the options: \n 1) santa tell me \n 2) snowman")
    false = True
    while false == True:    
        if choice == "1":
            pygame.mixer.music.load("Ariana Grande – Santa Tell Me.mp3")
            pygame.mixer.music.play()
            pygame.time.Clock().tick(10)
            false = False
        if choice == "2":
            pygame.mixer.music.load("Snowman - Sia (Lyrics).mp3")
            pygame.mixer.music.play()
            pygame.time.Clock().tick(10)
            false = False
    if false == True:
        print("that is not a valid choice")
            
music_player()
window = tk.Tk()
window.geometry("600x600")
tk.Label(window, text = "Top", bg = "lightblue").pack(fill="x")
tk.Label(window, text = "Middle", bg = "lightgreen").pack(fill="both", expand = True)
tk.Label(window, text = "Bottom", bg = "lightpink").pack(fill="x")
