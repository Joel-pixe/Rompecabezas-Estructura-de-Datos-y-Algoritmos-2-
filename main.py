import customtkinter as ctk
import pygame 
from PIL import Image


pygame.mixer.init()
app = ctk.CTk()
app.title("HeadBreaking")
app.geometry("600x400")
button = ctk.CTkButton(app, text = "Soy un boton")
button.pack()
button.place(x = 300, y = 200)
app.mainloop()
