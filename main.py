import customtkinter as ctk
import pygame 
from PIL import Image
from jugar import CrearContenedorJuego

pygame.mixer.init()
app = ctk.CTk()
app.title("HeadBreaking")
app.geometry("600x400")

def clicJuego():
    contenedorMenu.place_forget()
    contenedorJuego.place(relx=0.5, rely=0.5, anchor="center")

def regresarMenu():
    contenedorJuego.place_forget()
    contenedorMenu.place(relx=0.5, rely=0.5, anchor="center")

contenedorMenu = ctk.CTkFrame(app, fg_color="transparent")
contenedorMenu.place(relx=0.5, rely=0.5, anchor="center")

contenedorBotones = ctk.CTkFrame(contenedorMenu, fg_color = "transparent")
contenedorBotones.pack(pady = 20)

botonJugar = ctk.CTkButton(contenedorBotones, text = "Jugar", command=clicJuego)
botonJugar.pack()

botonConfiguracion = ctk.CTkButton(contenedorBotones, text = "Configuración")
botonConfiguracion.pack()

imgLogo = ctk.CTkImage(light_image=Image.open("logo.png"), dark_image=Image.open("logo.png"), size=(200, 200))
labelImagen = ctk.CTkLabel(contenedorMenu, image = imgLogo, text = "")
labelImagen.pack()

contenedorBotones.place(relx = 0.5, rely = 0.5, anchor = "center")
contenedorBotones.pack(pady = 50)

contenedorJuego = CrearContenedorJuego(app, regresarMenu)

app.mainloop()



