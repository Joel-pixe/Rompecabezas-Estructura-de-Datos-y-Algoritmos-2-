import customtkinter as ctk
import pygame 
from PIL import Image

pygame.mixer.init()

def CrearContenedorJuego(app, funcionVolver):
    contenedorJuego = ctk.CTkFrame(app, fg_color = "transparent") 
    
    labelTitulo = ctk.CTkLabel(contenedorJuego, text = "SELECCIONA EL MODO DE JUEGO")
    labelTitulo.pack(pady = 20)
    
    botonRegresar = ctk.CTkButton(contenedorJuego, text = "Volver al menú", command = funcionVolver)
    botonRegresar.pack(pady = 20)
    
    return contenedorJuego

