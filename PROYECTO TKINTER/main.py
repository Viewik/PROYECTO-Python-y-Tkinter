import tkinter as tk
from tkinter import messagebox

# Crear ventana principal
root = tk.Tk()
root.title("Lista de Tareas de Aaron")
root.geometry("400x400")

# Lista para guardar las tareas
tareas = []

# Función para añadir tarea
def agregar_tarea():
    tarea = entrada.get()
    if tarea != "":
        tareas.append(tarea)
        actualizar_lista()
        entrada.delete(0, tk.END)
    else:
        messagebox.showwarning("Atención", "Ingresa una tarea")

# Función para eliminar tarea seleccionada
def eliminar_tarea():
    seleccion = lista.curselection()
    if seleccion:
        index = seleccion[0]
        tareas.pop(index)
        actualizar_lista()
    else:
        messagebox.showwarning("Atención", "Selecciona una tarea para eliminar")

# Actualizar la lista en la interfaz
def actualizar_lista():
    lista.delete(0, tk.END)
    for t in tareas:
        lista.insert(tk.END, t)

# Widgets
entrada = tk.Entry(root, width=30)
entrada.pack(pady=10)

boton_agregar = tk.Button(root, text="Agregar Tarea", command=agregar_tarea)
boton_agregar.pack(pady=5)

boton_eliminar = tk.Button(root, text="Eliminar Tarea", command=eliminar_tarea)
boton_eliminar.pack(pady=5)

lista = tk.Listbox(root, width=50)
lista.pack(pady=10)

# Ejecutar la app
root.mainloop()
