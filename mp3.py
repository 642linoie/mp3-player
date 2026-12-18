from PIL import Image
import tkinter as tk
import os
import pygame
window = tk.Tk()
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

playing = False
pygame.mixer.music.load("Ariana Grande – Santa Tell Me.mp3")
window.title("music")
def popup():
    gui = tk.Toplevel(window)
    gui.title("music player")
    gui.geometry("250x150")
    label = tk.Label(gui, text = "pause/play")
    label.pack(pady=20)
popup()
window.mainloop()