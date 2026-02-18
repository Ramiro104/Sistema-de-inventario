import tkinter as tk
from tkinter import ttk, messagebox
from database import (
    crear_base_datos,
    insertar_equipo,
    obtener_equipos,
    eliminar_equipo,
    actualizar_equipo,
    buscar_equipos,
    exportar_a_excel,
)
crear_base_datos()


# Inicializar base de datos
crear_base_datos()


# ================= FUNCIONES =================

def cargar_equipos(datos=None):
    """Carga equipos en la tabla."""
    for fila in tabla.get_children():
        tabla.delete(fila)

    if datos is None:
        datos = obtener_equipos()

    for equipo in datos:
        tabla.insert("", tk.END, values=equipo)



def guardar_equipo():
    nombre = entry_nombre.get()
    marca = entry_marca.get()
    serie = entry_serie.get()
    ubicacion = entry_ubicacion.get()
    estado = combo_estado.get()

    if not nombre:
        messagebox.showwarning("Validación", "El nombre es obligatorio")
        return

    insertar_equipo(nombre, marca, serie, ubicacion, estado)
    limpiar_campos()
    cargar_equipos()



def seleccionar_equipo(event):
    fila = tabla.selection()
    if fila:
        datos = tabla.item(fila)["values"]

        entry_nombre.delete(0, tk.END)
        entry_marca.delete(0, tk.END)
        entry_serie.delete(0, tk.END)
        entry_ubicacion.delete(0, tk.END)

        entry_nombre.insert(0, datos[1])
        entry_marca.insert(0, datos[2])
        entry_serie.insert(0, datos[3])
        entry_ubicacion.insert(0, datos[4])
        combo_estado.set(datos[5])



def eliminar_seleccionado():
    fila = tabla.selection()
    if not fila:
        return

    confirmar = messagebox.askyesno("Confirmar", "¿Eliminar equipo seleccionado?")
    if confirmar:
        id_equipo = tabla.item(fila)["values"][0]
        eliminar_equipo(id_equipo)
        cargar_equipos()



def actualizar_seleccionado():
    fila = tabla.selection()
    if not fila:
        return

    id_equipo = tabla.item(fila)["values"][0]

    nombre = entry_nombre.get()
    marca = entry_marca.get()
    serie = entry_serie.get()
    ubicacion = entry_ubicacion.get()
    estado = combo_estado.get()

    actualizar_equipo(id_equipo, nombre, marca, serie, ubicacion, estado)
    limpiar_campos()
    cargar_equipos()



def filtrar_equipos(event):
    texto = entry_buscar.get()
    datos = buscar_equipos(texto)
    cargar_equipos(datos)



def limpiar_campos():
    entry_nombre.delete(0, tk.END)
    entry_marca.delete(0, tk.END)
    entry_serie.delete(0, tk.END)
    entry_ubicacion.delete(0, tk.END)
    combo_estado.set("")


# ================= INTERFAZ =================

ventana = tk.Tk()
ventana.title("Sistema de Inventario TI")
ventana.geometry("900x600")
ventana.configure(bg="#f4f6f9")

# ===== TÍTULO =====
label_titulo = tk.Label(
    ventana,
    text="Sistema de Inventario TI",
    font=("Segoe UI", 20, "bold"),
    bg="#f4f6f9",
    fg="#2c3e50",
)
label_titulo.pack(pady=10)

# ===== FRAME PRINCIPAL =====
frame_principal = tk.Frame(ventana, bg="#f4f6f9")
frame_principal.pack(fill="both", expand=True, padx=20, pady=10)

# ===== FORMULARIO =====
frame_form = tk.LabelFrame(
    frame_principal,
    text="Datos del Equipo",
    font=("Segoe UI", 11, "bold"),
    bg="#ffffff",
    padx=15,
    pady=10,
)
frame_form.pack(fill="x", pady=10)

labels = ["Nombre", "Marca", "Serie", "Ubicación", "Estado"]

for i, texto in enumerate(labels):
    tk.Label(frame_form, text=texto, bg="#ffffff").grid(row=i, column=0, sticky="w", pady=3)

entry_nombre = ttk.Entry(frame_form, width=40)
entry_marca = ttk.Entry(frame_form, width=40)
entry_serie = ttk.Entry(frame_form, width=40)
entry_ubicacion = ttk.Entry(frame_form, width=40)
combo_estado = ttk.Combobox(frame_form, values=["Operativo", "En reparación", "Baja"], width=37)

widgets = [entry_nombre, entry_marca, entry_serie, entry_ubicacion, combo_estado]

for i, widget in enumerate(widgets):
    widget.grid(row=i, column=1, pady=3, padx=5)

# ===== BOTONES =====
frame_botones = tk.Frame(frame_form, bg="#ffffff")
frame_botones.grid(row=6, columnspan=2, pady=10)

boton_guardar = ttk.Button(frame_botones, text="Guardar", command=guardar_equipo)
boton_actualizar = ttk.Button(frame_botones, text="Actualizar", command=actualizar_seleccionado)
boton_eliminar = ttk.Button(frame_botones, text="Eliminar", command=eliminar_seleccionado)
boton_limpiar = ttk.Button(frame_botones, text="Limpiar", command=limpiar_campos)

for i, btn in enumerate([boton_guardar, boton_actualizar, boton_eliminar, boton_limpiar]):
    btn.grid(row=0, column=i, padx=5)

# ===== BUSCADOR =====
frame_buscar = tk.Frame(frame_principal, bg="#f4f6f9")
frame_buscar.pack(fill="x", pady=5)

tk.Label(frame_buscar, text="Buscar:", bg="#f4f6f9").pack(side="left")
entry_buscar = ttk.Entry(frame_buscar)
entry_buscar.pack(side="left", padx=5)
entry_buscar.bind("<KeyRelease>", filtrar_equipos)

boton_exportar = ttk.Button(frame_buscar, text="Exportar a Excel", command=exportar_a_excel)
boton_exportar.pack(side="right")

# ===== TABLA =====
columnas = ("ID", "Nombre", "Marca", "Serie", "Ubicación", "Estado")

style = ttk.Style()
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
style.configure("Treeview", rowheight=25)

tabla = ttk.Treeview(frame_principal, columns=columnas, show="headings")

for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, anchor="center")

tabla.pack(fill="both", expand=True)
tabla.bind("<<TreeviewSelect>>", seleccionar_equipo)

# Cargar datos iniciales
cargar_equipos()

# ===== MENÚ SUPERIOR =====
menu_barra = tk.Menu(ventana)

menu_archivo = tk.Menu(menu_barra, tearoff=0)
menu_archivo.add_command(label="Exportar a Excel", command=exportar_a_excel)
menu_archivo.add_separator()
menu_archivo.add_command(label="Salir", command=ventana.quit)

menu_ayuda = tk.Menu(menu_barra, tearoff=0)
menu_ayuda.add_command(
    label="Acerca de",
    command=lambda: messagebox.showinfo(
        "Acerca de",
        "Sistema de Inventario TI\nDesarrollado por Ramiro"
    ),
)

menu_barra.add_cascade(label="Archivo", menu=menu_archivo)
menu_barra.add_cascade(label="Ayuda", menu=menu_ayuda)

ventana.config(menu=menu_barra)

ventana.mainloop()
