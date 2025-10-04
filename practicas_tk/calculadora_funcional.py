import tkinter as tk

def sumar():
    try:
        n1 = float(entrada1.get())
        n2 = float(entrada2.get())
        resultado.set(n1 + n2)
    except ValueError:
        resultado.set("Error")

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Calculadora funcional")
ventana.geometry("250x180")

# Variable para mostrar el resultado
resultado = tk.StringVar()

# Etiqueta y entrada del primer número
tk.Label(ventana, text="Número 1:").pack(pady=5)
entrada1 = tk.Entry(ventana)
entrada1.pack()

# Etiqueta y entrada del segundo número
tk.Label(ventana, text="Número 2:").pack(pady=5)
entrada2 = tk.Entry(ventana)
entrada2.pack()

# Botón para sumar
tk.Button(ventana, text="Sumar", command=sumar).pack(pady=10)

# Etiquetas para mostrar el resultado
tk.Label(ventana, text="Resultado:").pack()
tk.Label(ventana, textvariable=resultado, fg="orange").pack()

# Mantener la ventana abierta
ventana.mainloop()