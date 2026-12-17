from PIL import Image
import tkinter as tk
import pygame
def music_player():
    pygame.init()
    choice = None
    while True:
        choice = input("what song would you like to play? here are the options: \n 1) santa tell me \n 2) snowman\n")  
        if choice == "1":
            pygame.mixer.music.load("Ariana Grande – Santa Tell Me.mp3")
            image = Image.open("santa.jpg")
            image.show()
            pygame.mixer.music.play()
            break
        elif choice == "2":
            pygame.mixer.music.load("Snowman - Sia (Lyrics).mp3")
            im = Image.open("snowman.jpg")
            im.show()
            pygame.mixer.music.play()
            pygame.time.Clock().tick(10)
            break
        else:
            print("you have not selected a valid song, please try again: ")
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
music_player()
window = tk.Tk()
window.geometry("600x600")
tk.Label(window, text = "Top", bg = "lightblue").pack(fill="x")
tk.Label(window, text = "Middle", bg = "lightgreen").pack(fill="both", expand = True)
tk.Label(window, text = "Bottom", bg = "lightpink").pack(fill="x")
