from tkinter import *
from tkinter import ttk

# Función para mostrar la sección correspondiente a la letra
def mostrar_seccion(letra):
    for seccion in secciones.values():
        seccion.pack_forget()
    secciones[letra].pack(fill="both", expand=True)

def abrir_vinculo(palabra):
    label_ejemplo.config(text=f"se abrió el vínculo de '{palabra}'")
    mostrar_seccion("Ejemplo")


# Función para mostrar la sección de resultados de la búsqueda
def buscar_palabra(): #TODO change link color with blue as default and volver as purple
    palabra = entry_busqueda.get()
    label_resultados.config(text=f"Resultados de '{palabra}'")
    link.bind("<Button-1>", lambda x:abrir_vinculo(palabra))

    mostrar_seccion("Resultados")

# Función para crear el popup con el gráfico
def crear_popup():
    popup = Toplevel(root)
    
    Label(popup, text="Este es un gráfico", font=("Arial", 15)).pack(pady=10)
 
    try:
        image = PhotoImage(file="bubble.gif")
        img = Label(popup, image=image)
        img.image = image
        img.pack(pady=10)


        width = image.width() + 150
        height = image.height() + 120
        wstr = str(width)
        hstr = str(height)
    except TclError:
        Label(popup, text="No se pudo cargar la imagen").pack(pady=10)
        wstr = "600"
        hstr = "700"
    
    credito = Label(popup, 
        text="tomado de \nhttps://www.stuff.co.nz/technology/blogs/cool-kit/1878659/Some-random-graphs", 
        font=("Arial", 8))
    credito.pack(pady=10) 
    popup.geometry(f"{wstr}x{hstr}")
    popup.title("Gráfico")



# Función para mostrar la ventana de créditos
def mostrar_creditos():
    ventana_creditos = Toplevel(root)
    ventana_creditos.geometry("400x300+150+150")
    ventana_creditos.title("Créditos")
    
    Label(ventana_creditos, text="Computabilidad y Complejidad, Grupo 2").pack(pady=5)
    Label(ventana_creditos, text="Camila Fariñas Ortega, C22876").pack(pady=5)
    Label(ventana_creditos, text="Marcelo Picado Leiva, C15950").pack(pady=5)
    Label(ventana_creditos, text="Sebastian Barquero Melendez, C4A371").pack(pady=5)
    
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

#boton de buscar
ttk.Button(frame_busqueda, text="Buscar", command=buscar_palabra).pack(side=LEFT, padx=5)

#usar un bind para que la tecla enter realice una busqueda 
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
ttk.Button(seccion_inicio, text="Abrir gráfico", command=crear_popup).pack(pady=10)
ttk.Button(seccion_inicio, text="Créditos", command=mostrar_creditos).pack(pady=10)
secciones["Inicio"] = seccion_inicio

#sección de resultados de la busqueda por input
seccion_resultados = Frame(frame_secciones)
label_resultados = Label(seccion_resultados, text="", font=("Arial", 24))
label_resultados.pack(pady=20)
link = Label(seccion_resultados, text="ver más", fg="blue", cursor="hand2")
link.pack(pady=20)
Button(seccion_resultados, text="Volver", command=lambda: mostrar_seccion("Inicio")).pack(side=BOTTOM, pady=10)
secciones["Resultados"] = seccion_resultados

seccion_ejemplo = Frame(frame_secciones)
label_ejemplo = Label(seccion_ejemplo, text="", font=("Arial", 24))
label_ejemplo.pack(pady=20)
Button(seccion_ejemplo, text="Volver", command=lambda: mostrar_seccion("Resultados")).pack(side=BOTTOM, pady=10)
secciones["Ejemplo"] = seccion_ejemplo


# mostrar la seccion de inicio 
mostrar_seccion("Inicio")

#correr programa
root.mainloop()
