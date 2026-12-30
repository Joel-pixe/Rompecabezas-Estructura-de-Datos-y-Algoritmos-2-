import customtkinter as ctk
import pygame 
from PIL import Image


pygame.mixer.init()
app = ctk.CTk()
app.title("HeadBreaking")
app.geometry("600x400")

contenedorBotones = ctk.CTkFrame(app, fg_color = "transparent")
contenedorBotones.pack(pady = 20)

botonJugar = ctk.CTkButton(contenedorBotones, text = "Jugar")
botonJugar.pack()

botonAutomatico = ctk.CTkButton(contenedorBotones, text = "Automatico")
botonAutomatico.pack()

botonConfiguracion = ctk.CTkButton(contenedorBotones, text = "Configuración")
botonConfiguracion.pack()

imgLogo = ctk.CTkImage(light_image=Image.open("logo.png"), dark_image=Image.open("logo.png"), size=(200, 200))
labelImagen = ctk.CTkLabel(app, image = imgLogo, text = "")
labelImagen.pack()

contenedorBotones.place(relx = 0.5, rely = 0.5, anchor = "center")
contenedorBotones.pack(pady = 50)

app.mainloop()



