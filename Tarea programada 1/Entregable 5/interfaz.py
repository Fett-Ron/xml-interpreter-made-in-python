import matplotlib.pyplot as plt
from tkinter import *
from tkinter import ttk
from parser_1 import storage    
import webbrowser
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from search_utils import Searcher

def mostrar_inicio():
    for seccion in secciones.values():
        seccion.pack_forget()
    secciones["Inicio"].pack(fill="both", expand=True)

def mostrar_resultados():
    for widget in secciones["Resultados"].winfo_children():
        widget.destroy()    
    for widget in secciones["Resultados"].winfo_children():
        widget.destroy()

    palabra = entry_busqueda.get()
    label_resultados_titulo = Label(seccion_resultados, text="", font=("Arial", 24))
    label_resultados_titulo.pack(pady=20)
    label_resultados_titulo.config(text=f"Resultados de '{palabra}'")
        # Crear un frame para los títulos con scrollbar
    frame_canvas = Frame(secciones["Resultados"])
    frame_canvas.pack(fill="both", expand=True)

    canvas = Canvas(frame_canvas)
    scrollbar = Scrollbar(frame_canvas, orient="vertical", command=canvas.yview)
    canvas.config(yscrollcommand=scrollbar.set)
    
    scrollable_frame = Frame(canvas)
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.pack(side=LEFT, fill="both", expand=True)
    scrollbar.pack(side=RIGHT, fill="y")

    # Obtener títulos que comienzan con la letra seleccionada y ordenarlos
    resultados = searcher.buscar_resultados(palabra)

    # Mostrar los títulos en el frame con scrollbar
    for id in resultados:
        Button(scrollable_frame, text=storage.dictionary.mainDict[id]["title"], anchor="w", command=lambda x=id: mostrar_articulo(x)).pack(fill="x", padx=10, pady=2)

    # Botón para volver al inicio
    Button(secciones["Resultados"], text="Volver", command=mostrar_inicio).pack(side=BOTTOM, pady=10)


    secciones["Resultados"].pack(fill="both", expand=True)


# Función para mostrar la sección correspondiente a la letra
def mostrar_seccion(letra):
    for seccion in secciones.values():
        seccion.pack_forget()
    secciones[letra].pack(fill="both", expand=True)
    if letra == "Inicio":
        mostrar_inicio()
    elif letra == "Resultados":
        mostrar_resultados()
    else:
        actualizar_titulos(letra)
        secciones[letra].pack(fill="both", expand=True)

# Función para actualizar los títulos de la sección basada en la letra seleccionada
def actualizar_titulos(letra):
    # Limpiar la sección antes de añadir nuevos elementos
    for widget in secciones[letra].winfo_children():
        widget.destroy()

    # Mostrar título de la sección
    Label(secciones[letra], text=f"Sección {letra}", font=("Arial", 24)).pack(pady=10)

    # Crear un frame para los títulos con scrollbar
    frame_canvas = Frame(secciones[letra])
    frame_canvas.pack(fill="both", expand=True)

    canvas = Canvas(frame_canvas)
    scrollbar = Scrollbar(frame_canvas, orient="vertical", command=canvas.yview)
    canvas.config(yscrollcommand=scrollbar.set)
    
    scrollable_frame = Frame(canvas)
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.pack(side=LEFT, fill="both", expand=True)
    scrollbar.pack(side=RIGHT, fill="y")

    # Obtener títulos que comienzan con la letra seleccionada y ordenarlos
    titulos_filtrados = sorted([articulo['title'] for articulo in storage.dictionary.mainDict.values() if articulo['title'].startswith(letra)])

    # Mostrar los títulos en el frame con scrollbar
    for titulo in titulos_filtrados:
        Button(scrollable_frame, text=titulo, anchor="w", command=lambda t=titulo: buscar_id_articulo(t)).pack(fill="x", padx=10, pady=2)

    # Botón para volver al inicio
    Button(secciones[letra], text="Volver", command=mostrar_inicio).pack(side=BOTTOM, pady=10)


def ocultar_articulo(canvas, scrollbar):
    canvas.pack_forget() 
    scrollbar.pack_forget() 

def buscar_id_articulo(titulo):
    for articulo_id, articulo in storage.dictionary.mainDict.items():
        if articulo["title"] == titulo:
            mostrar_articulo(articulo_id)
            break

def mostrar_articulo(id_articulo):
    articulo = storage.dictionary.mainDict[id_articulo]
    
    # Ocultar todas las secciones para mostrar solo el artículo
    for seccion in secciones.values():
        seccion.pack_forget()
    
    # Create a Canvas to hold the frame and make it scrollable
    canvas = Canvas(frame_secciones)
    canvas.pack(side=LEFT, fill="both", expand=True)

    # Add a vertical scrollbar
    scrollbar = Scrollbar(frame_secciones, orient="vertical", command=canvas.yview)
    scrollbar.pack(side=RIGHT, fill="y")
    canvas.configure(yscrollcommand=scrollbar.set)

    # Create a frame inside the canvas
    frame_articulo = Frame(canvas)
    
    # Create a window inside the canvas to hold the frame
    canvas.create_window((0, 0), window=frame_articulo, anchor='nw')
    
    # Ensure the frame size adapts to the canvas size
    frame_articulo.bind("<Configure>", lambda event: canvas.configure(scrollregion=canvas.bbox("all")))
    
    # Título centrado
    title_label = Label(frame_articulo, text=articulo['title'], font=('Arial', 16, 'bold'))
    title_label.pack(pady=10, padx=10)
    
    # Contenido alineado a la izquierda
    also_called_label = Label(frame_articulo, text=f"Also Called: {', '.join(articulo['alsoCalled'])}", justify='left', anchor='w')
    also_called_label.pack(fill='x', padx=20)

    url_label = Label(frame_articulo, text="Visitar URL", fg="blue", cursor="hand2", justify='left', anchor='w')
    url_label.pack(fill='x', padx=20)
    url_label.bind("<Button-1>", lambda event:llevar_a_url(articulo["url"]))

    summary_label = Label(frame_articulo, text=f"Summary: {articulo['fullSummary']}", wraplength=root.winfo_width(), justify='left', anchor='w')
    summary_label.pack(fill='x', padx=20, pady=10)
    
    # Botón de "Volver" a la sección anterior
    back_button = Button(frame_articulo, text="Volver", command=lambda: ocultar_articulo(canvas, scrollbar) or mostrar_seccion("Inicio"))
    back_button.pack(pady=10)

# Función para mostrar la sección de resultados de la búsqueda
def buscar_palabra(): #TODO change link color with blue as default and volver as purple
    mostrar_seccion("Resultados")

def actualizar_autocompletado(event):
    texto = entry_busqueda.get().strip().lower()
    listbox_sugerencias.delete(0, END)
    
    if texto:
        coincidencias = [articulo["title"] for articulo in storage.dictionary.mainDict.values() if texto in articulo["title"].lower()][:5]
        
        if coincidencias:
            for coincidencia in coincidencias:
                listbox_sugerencias.insert(END, coincidencia)
            
            # Ubicación y visualización de listbox
            x = entry_busqueda.winfo_rootx() - root.winfo_rootx()
            y = entry_busqueda.winfo_rooty() - root.winfo_rooty() + entry_busqueda.winfo_height()
            listbox_sugerencias.place(x=x, y=y)
            listbox_sugerencias.selection_set(0)  # Resalta primera coincidencia
        else:
            listbox_sugerencias.place_forget()
    else:
        listbox_sugerencias.place_forget()

    listbox_sugerencias.lift()  # Se asegura que esté al frente

# ocultar la barra de autocompletado al hacer clic fuera o con "Esc"
def ocultar_sugerencias(event):
    listbox_sugerencias.place_forget()

# seleccion de sugerencia con un clic
def seleccionar_sugerencia(event):
    seleccion_indices = listbox_sugerencias.curselection()  # Obtiene los índices seleccionados
    
    if seleccion_indices:  # Verifica que haya una selección
        index = seleccion_indices[0]  # Obtiene el primer índice seleccionado
        seleccion = listbox_sugerencias.get(index)  # Obtiene el texto en ese índice
        
        entry_busqueda.delete(0, END)
        entry_busqueda.insert(0, seleccion)
        listbox_sugerencias.place_forget()


# popup con grafico
def crear_grafico():
    popup = Toplevel(root)
    popup.geometry("1000x700")
    popup.title("Gráfico de Barras")

    categorias = storage.infoCatCounts.keys()
    valores = storage.infoCatCounts.values()

    # crear el grafico de barras
    fig, ax = plt.subplots(figsize=(15, 6))
    ax.bar(categorias, valores, color='skyblue')
    ax.set_title("Apariciones de cada Information Category")
    ax.set_xlabel("Categorías")
    ax.set_ylabel("Apariciones")

    plt.xticks(rotation=90, fontsize=8)
    plt.yticks(fontsize=8)
    plt.tight_layout()
    # integrar el grfico en el popup
    canvas = FigureCanvasTkAgg(fig, master=popup)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

    # boton para cerrar el popup
    Button(popup, text="Cerrar", command=popup.destroy).pack(pady=10)

def llevar_a_url(url):
    webbrowser.open(url)

# Función para mostrar la ventana de créditos
def mostrar_creditos():
    ventana_creditos = Toplevel(root)
    ventana_creditos.geometry("400x300+150+150")
    ventana_creditos.title("Créditos")
    
    Label(ventana_creditos, text="Computabilidad y Complejidad, Grupo 2").pack(pady=5)
    Label(ventana_creditos, text="Camila Fariñas Ortega, C22876").pack(pady=5)
    Label(ventana_creditos, text="Marcelo Picado Leiva, C15950").pack(pady=5)
    
    Button(ventana_creditos, text="Volver", command=ventana_creditos.destroy).pack(side=BOTTOM, pady=20)



#root es nuestra ventana principal
root = Tk()
root.title("Información Médica")
root.configure(background="light blue")
root.minsize(500, 500)
root.maxsize(2000, 9000)
width = int(root.winfo_screenwidth()*0.8)
height = int(root.winfo_screenheight()*0.7)
wstr = str(width)
hstr = str(height)
root.geometry(f"{wstr}x{hstr}")

# barra de busqueda e ingresar texto
frame_busqueda = Frame(root)
frame_busqueda.pack(side=TOP, pady=10)

entry_busqueda = Entry(frame_busqueda, width=40)
entry_busqueda.pack(side=LEFT, padx=5)
entry_busqueda.bind("<KeyRelease>", actualizar_autocompletado)
listbox_sugerencias = Listbox(root, width=40, height=5)
listbox_sugerencias.bind("<ButtonRelease-1>", seleccionar_sugerencia)
root.bind("<Escape>", ocultar_sugerencias)

ttk.Button(frame_busqueda, text="Buscar", command=buscar_palabra).pack(side=LEFT, padx=5)
entry_busqueda.bind("<Return>", lambda event: buscar_palabra())

#barra de letras es un frame
frame_letras = Frame(root)
frame_letras.pack(side=TOP, pady=10)

#secciones para cada letra
frame_secciones = Frame(root)
frame_secciones.pack(fill="both", expand=True)

#este diccionario va a servir para almacenar todos los frames para cada letra
secciones = {}

#crea botones para cada letra
for letra in "ABCDEFGHIJKLMNOPQRSTUVWXYZ": 
    #se usan funciones lambda debido al funcoinamiento 
    #de button, que requiere una referencia a una funcion
    Button(frame_letras, text=letra, command=lambda l=letra: mostrar_seccion(l)).pack(side=LEFT, padx=2)

    seccion = Frame(frame_secciones)
    Label(seccion, text=f"Sección {letra}", font=("Arial", 24)).pack(pady=20)
    Button(seccion, text="Volver", command=lambda: mostrar_seccion("Inicio")).pack(side=BOTTOM, pady=10)
    secciones[letra] = seccion

#se crean el texto y los botones del homepage
seccion_inicio = Frame(frame_secciones)
Label(seccion_inicio, text="Información Médica", font=("Arial", 24)).pack(pady=20)
ttk.Button(seccion_inicio, text="Abrir gráfico", command=crear_grafico).pack(pady=10)
ttk.Button(seccion_inicio, text="Créditos", command=mostrar_creditos).pack(pady=10)
secciones["Inicio"] = seccion_inicio

#sección de resultados de la busqueda por input
seccion_resultados = Frame(frame_secciones)
Button(seccion_resultados, text="Volver", command=lambda: mostrar_seccion("Inicio")).pack(side=BOTTOM, pady=10)
secciones["Resultados"] = seccion_resultados

# mostrar la seccion de inicio 
mostrar_inicio()

searcher = Searcher(storage.dictionary.mainDict)

#correr programa
root.mainloop()
