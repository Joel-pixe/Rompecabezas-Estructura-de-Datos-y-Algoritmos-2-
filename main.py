import tkinter as tk

ventana = tk.Tk()
ventana.title("Mi primera ventana")
ventana.geometry("400x250")

etiqueta = tk.Label(ventana, text="Hola, ndo", font=("Arial", 14))
etiqueta.pack(pady=20)

boton = tk.Button(ventana, text="Saludar", command=lambda: etiqueta.config(text="¡Listo!"))
boton.pack()

ventana.mainloop()
