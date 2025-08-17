import tkinter as ttk

ventana = ttk.Tk()
ventana.title("Practica 02 Python")
ventana .geometry("520x480")
Etiqueta1 = ttk.Label(ventana, text="Ingrese Nombre: ", font=("Arial", 20))
Etiqueta1.place(x=120, y=100)
entrada = ttk.Entry()
entrada.place(x=120, y=160, width=200)
botonAceptar = ttk.Button(text="Aceptar")
botonAceptar.place(x=150, y=200)
botonCancelar = ttk.Button(text="Cancelar")
botonCancelar.place(x=280, y=200)
ventana.mainloop()
