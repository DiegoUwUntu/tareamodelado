# ==========================
# Juego de la Vida (Tkinter)
# ==========================
import numpy as ny
import tkinter as tk


# --------------------------
# Parámetros y estado global
# --------------------------
dimension_matriz = 20
vivo = 1
muerto = 0

# Matriz (cuadrícula) inicial: todo muerto (0)
cuadricula = ny.full((dimension_matriz, dimension_matriz), muerto)


# ---------------------------------------------------------
# MODELO: Reglas del Juego de la Vida 
# ---------------------------------------------------------

def actualizar_siguiente_generacion(cuadricula):
    #Calcula la siguiente generación aplicando las reglas de Conway. Mantiene fronteras "toroidales" (se usa % dimension_matriz). Retorna una nueva matriz con el siguiente estado.
    nueva_cuadricula = cuadricula.copy()
    for i in range(dimension_matriz):
        for j in range(dimension_matriz):
             # Suma de los 8 vecinos usando índices circulares (%)
            contadorVivos = int(cuadricula[i, (j-1) % dimension_matriz] 
    + cuadricula[i, (j+1) % dimension_matriz] 
    + cuadricula[(i-1) % dimension_matriz, j] 
    + cuadricula[(i+1) % dimension_matriz, j] 
    + cuadricula[(i-1) % dimension_matriz, (j-1) % dimension_matriz] 
    + cuadricula[(i-1) % dimension_matriz, (j+1) % dimension_matriz] 
    + cuadricula[(i+1) % dimension_matriz, (j-1) % dimension_matriz] 
    + cuadricula[(i+1) % dimension_matriz, (j+1) % dimension_matriz])
             # Reglas:
            # - Una célula viva muere si tiene menos de 2 o más de 3 vecinos vivos.
            # - Una célula muerta revive si tiene exactamente 3 vecinos vivos.
            if cuadricula[i, j] == vivo:
                if (contadorVivos<2) or (contadorVivos>3):
                    nueva_cuadricula[i, j] = muerto
            else:
                if contadorVivos == 3:
                    nueva_cuadricula[i, j] = vivo

    return nueva_cuadricula


# -------------------------
# VISTA: Configuración Tkinter
# -------------------------

root = tk.Tk()
root.resizable(0,0)


# ---------------------------------------------
# Control de celdas: clic para alternar 0 / 1
# ---------------------------------------------

def clic (i,j, cuadricula, botones):
    #Alterna el estado de la celda (i, j) entre 0 (muerto) y 1 (vivo), y actualiza el color del botón correspondiente.

    # Alternar estado
    if cuadricula[i,j] == 0:
        cuadricula[i,j] = 1
    else: 
        cuadricula[i,j] = 0
    
    # Pintar según estado
    if cuadricula[i, j]:
        botones[i][j].config(bg='black')
    else:
        botones[i][j].config(bg='white')


# -----------------------------------------
# Creación de la malla de botones (tablero)
# -----------------------------------------        

botones = []
for i in range (dimension_matriz):
    fila = []
    for j in range (dimension_matriz):

        # Color inicial según estado actual de la celda
        if cuadricula[i, j]:
            color = 'black'
        else:
            color = 'white'

         # Botón de celda con callback que llama a 'clic'
        boton = tk.Button(
            root,
            command = lambda i=i, j=j: clic(i, j, cuadricula, botones),
            height = 1,
            width = 2,
            bg = color
        )
        fila.append(boton)
    botones.append(fila)

# Ubicar todos los botones en la grilla de Tkinter
for i in range (dimension_matriz):
    for j in range(dimension_matriz):
        botones[i][j].grid(row=i, column=j)


# ---------------------------------------------
# Bucle de actualización 
# ---------------------------------------------

def actualizar_interfaz():
    # Avanza una generación, repinta todos los botones según el nuevo estado y programa la siguiente actualización si 'en_ejecucion' es True.
    global cuadricula
    # Aplicar reglas del juego para obtener la siguiente generación
    cuadricula = actualizar_siguiente_generacion(cuadricula)
     # Repintar el tablero completo
    for i in range(dimension_matriz):
        for j in range(dimension_matriz):
            if cuadricula[i, j]:
                botones[i][j].config(bg='black')
            else:
                botones[i][j].config(bg='white')
    # Programar siguiente paso si está en ejecución            
    if en_ejecucion:
        root.after(200, actualizar_interfaz)


# --------------------------------
# Controles: iniciar / detener / etc.
# --------------------------------

def iniciar():
    #Inicia el avance automático de generaciones.
    global en_ejecucion
    en_ejecucion =True
    actualizar_interfaz()

def detener():
    #Detiene el avance automático.
    global en_ejecucion
    en_ejecucion = False
    
def siguiente_paso():
    #Avanza una generación si no está en ejecución automática.
    if not en_ejecucion:
        actualizar_interfaz()

def limpiar():
    #Detiene la simulación, pone todas las celdas en 0 (muerto) y repinta toda la malla.
    global cuadricula
    detener()
    cuadricula = ny.full((dimension_matriz,dimension_matriz), muerto)
    for i in range(dimension_matriz):
        for j in range(dimension_matriz):
            if cuadricula[i, j]:
                botones[i][j].config(bg='black')
            else:
                botones[i][j].config(bg='white')


# -----------------------
# Botones de la interfaz
# -----------------------

boton_inicio = tk.Button(root, text="Comenzar", command=lambda: iniciar())
boton_inicio.grid(row=dimension_matriz, column=0, columnspan=dimension_matriz//4)

boton_detener = tk.Button(root, text="Detener", command=lambda: detener())
boton_detener.grid(row=dimension_matriz, column=dimension_matriz//4, columnspan=dimension_matriz//4)

boton_siguiente_paso = tk.Button(root, text="Siguiente paso", command=lambda: siguiente_paso())
boton_siguiente_paso.grid(row=dimension_matriz, column=2*dimension_matriz//4, columnspan=dimension_matriz//4)

boton_limpiar = tk.Button(root, text="Limpiar", command=lambda: limpiar())
boton_limpiar.grid(row=dimension_matriz, column=3*dimension_matriz//4, columnspan=dimension_matriz//4)

# Estado de ejecución 
en_ejecucion = False

# -------------------
# Lanzar la aplicación
# -------------------
root.mainloop()