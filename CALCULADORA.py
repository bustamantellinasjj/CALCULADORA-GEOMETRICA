# CALCULATOR.py ES MI PROGRAMA PRINCIPAL
# ARCHIVOS PROPIOS: formulas.py | menus.py
# CONTIENE FUNCIONES CREADAS PREVIAMENTE E IMPORTADAS PARA:
# formulas.py  → REALIZA CALCULOS MATEMATICOS.
# menus.py     → INTERFAZ DE COMUNICACION CON EL USUARIO (MENÚS, ENTRADA DE DATOS, RESULTADOS).

# (ORGANIZADAS POR FIGURA)
# AQUI SE IMPORTAN TODAS LAS FORMULAS GEOMETRICAS DESDE formulas.py
from formulas import (
    cuadrado_area, cuadrado_perimetro,                                        #CUADRADO
    circulo_area, circulo_perimetro,                                          #CIRCULO
    triangulo_eq_area, triangulo_eq_perimetro, triangulo_eq_altura,           #TRIANGULO EQUILATERO
    triangulo_rect_area, triangulo_rect_perimetro, triangulo_rect_hipotenusa, #TRIANGULO RECTANGULO
    pentagono_area, pentagono_perimetro, pentagono_apotema,                   #PENTAGONO
    rombo_area, rombo_perimetro, rombo_lado,                                  #ROMBO
    trapecio_area, trapecio_perimetro,                                        #TRAPECIO
    cubo_volumen, cubo_area_superficial,                                      #CUBO
    esfera_volumen, esfera_area_superficial,                                  #ESFERA
    cilindro_volumen, cilindro_area_superficial,                              #CILINDRO
    piramide_volumen, piramide_area_superficial,                              #PIRAMIDE
    cono_volumen, cono_area_superficial, cono_generatriz,                     #CONO
    prisma_volumen, prisma_area_superficial                                   #PRISMA
)

# AQUI SE IMPORTAN LAS FUNCIONES DE INTERFAZ DESDE menus.py.
from menus import (
    mostrar_menu,      # MUESTRA UN MENÚ Y RETORNA LA OPCIÓN ELEGIDA.
    pedir_valor,       # PIDE UN VALOR NUMÉRICO AL USUARIO CON VALIDACIÓN.
    mostrar_resultado, # MUESTRA EL RESULTADO DE UN CÁLCULO.
    mostrar_historial  # MUESTRA EL HISTORIAL DE LA SESIÓN.
)

# HISTORIAL DE CÁLCULOS REALIZADOS DURANTE LA SESIÓN (LISTA DE DICCIONARIOS).
historial = [] # LISTA VACIA PARA GUARDAR LOS RESULTADOS DE LA SESION.

# def guardar() → FUNCION PARA AGREGAR UN CALCULO AL HISTORIAL (LISTA).
def guardar(figura, calculo, resultado, unidad):
    historial.append({ # .append() → AGREGA UN NUEVO DICCIONARIO AL FINAL DE LA LISTA. | { → ABRE UN DICCIONARIO NUEVO.
        "figura":    figura,    # "figura" → ETIQUETA FIJA. | figura → NOMBRE DE LA FIGURA CALCULADA. (EJ: "Cuadrado").
        "calculo":   calculo,   # "calculo" → ETIQUETA FIJA. | calculo → TIPO DE CÁLCULO REALIZADO. (EJ: ÁREA, PERÍMETRO).
        "resultado": resultado, # "resultado" → ETIQUETA FIJA. | resultado → VALOR NUMÉRICO OBTENIDO DEL CÁLCULO. (EJ: 25.0).
        "unidad":    unidad     # "unidad" → ETIQUETA FIJA. | unidad → UNIDAD DE MEDIDA DEL RESULTADO. (EJ: cm², cm³).
    }) # } → CIERRA EL DICCIONARIO. | ) → CIERRA EL .append()


# ===================================================================================================================================================================
#  FIGURAS 2D
# ===================================================================================================================================================================

# def calcular_cuadrado() → FUNCION PARA CALCULAR EL AREA O PERIMETRO DE UN CUADRADO.
def calcular_cuadrado():
    opciones = ["Área", "Perímetro", "Volver"] # ARREGLO DE OPCIONES PARA EL MENÚ DE CALCULOS DEL CUADRADO.
    opcion = mostrar_menu("CUADRADO – ¿Qué deseas calcular?", opciones) # LLAMA mostrar_menu() Y GUARDA LA OPCION ELEGIDA.
    if opcion == 2: # SI EL USUARIO ELIGE "Volver", SE SALE DE LA FUNCION.
        return # LA FUNCION SE TERMINA AQUÍ SI EL USUARIO ELIGE VOLVER.
    lado = pedir_valor("Ingresa el lado") # UN SOLO LADO YA QUE TODOS SON IGUALES EN UN CUADRADO.
    if opcion == 0: # ÁREA DEL CUADRADO.
        res = cuadrado_area(lado) # LLAMA cuadrado_area(), LE PASA EL LADO Y GUARDA EL RESULTADO EN res.
        mostrar_resultado("Cuadrado", "Área", res, "cm²") # MUESTRA EL RESULTADO EN PANTALLA.
        guardar("Cuadrado", "Área", res, "cm²") # AGREGA EL CALCULO AL HISTORIAL.
    elif opcion == 1: # PERÍMETRO DEL CUADRADO.
        res = cuadrado_perimetro(lado) # LLAMA cuadrado_perimetro(), LE PASA EL LADO Y GUARDA EL RESULTADO EN res.
        mostrar_resultado("Cuadrado", "Perímetro", res, "cm") # MUESTRA EL RESULTADO EN PANTALLA.
        guardar("Cuadrado", "Perímetro", res, "cm") # AGREGA EL CALCULO AL HISTORIAL.


# def calcular_circulo() → FUNCION PARA CALCULAR EL AREA O PERIMETRO DE UN CÍRCULO.
def calcular_circulo():
    opciones = ["Área", "Perímetro (Circunferencia)", "Volver"] # ARREGLO DE OPCIONES PARA EL MENÚ DEL CÍRCULO.
    opcion = mostrar_menu("CÍRCULO – ¿Qué deseas calcular?", opciones) # LLAMA mostrar_menu() Y GUARDA LA OPCION ELEGIDA.
    if opcion == 2: # SI EL USUARIO ELIGE "Volver", SALE DE LA FUNCION.
        return
    radio = pedir_valor("Ingresa el radio") # SOLO SE PIDE EL RADIO, ES EL ÚNICO VALOR NECESARIO.
    if opcion == 0: # ÁREA DEL CÍRCULO.
        res = circulo_area(radio) # LLAMA circulo_area() Y GUARDA EL RESULTADO EN res.
        mostrar_resultado("Círculo", "Área", res, "cm²") # MUESTRA EL RESULTADO EN PANTALLA.
        guardar("Círculo", "Área", res, "cm²") # AGREGA EL CALCULO AL HISTORIAL.
    elif opcion == 1: # PERÍMETRO (CIRCUNFERENCIA) DEL CÍRCULO.
        res = circulo_perimetro(radio) # LLAMA circulo_perimetro() Y GUARDA EL RESULTADO EN res.
        mostrar_resultado("Círculo", "Perímetro", res, "cm") # MUESTRA EL RESULTADO EN PANTALLA.
        guardar("Círculo", "Perímetro", res, "cm") # AGREGA EL CALCULO AL HISTORIAL.


# def calcular_triangulo_eq() → FUNCION PARA CALCULAR ÁREA, PERÍMETRO O ALTURA DE UN TRIÁNGULO EQUILÁTERO.
def calcular_triangulo_eq():
    opciones = ["Área", "Perímetro", "Altura", "Volver"] # 4 OPCIONES: POR ESO "Volver" ES opcion == 3.
    opcion = mostrar_menu("TRIÁNGULO EQUILÁTERO – ¿Qué deseas calcular?", opciones)
    if opcion == 3:
        return
    lado = pedir_valor("Ingresa el lado") # UN SOLO LADO YA QUE LOS 3 SON IGUALES EN UN TRIÁNGULO EQUILÁTERO.
    if opcion == 0:
        res = triangulo_eq_area(lado)
        mostrar_resultado("Triángulo Equilátero", "Área", res, "cm²")
        guardar("Triángulo Equilátero", "Área", res, "cm²")
    elif opcion == 1:
        res = triangulo_eq_perimetro(lado)
        mostrar_resultado("Triángulo Equilátero", "Perímetro", res, "cm")
        guardar("Triángulo Equilátero", "Perímetro", res, "cm")
    elif opcion == 2:
        res = triangulo_eq_altura(lado)
        mostrar_resultado("Triángulo Equilátero", "Altura", res, "cm")
        guardar("Triángulo Equilátero", "Altura", res, "cm")


# def calcular_triangulo_rect() → FUNCION PARA CALCULAR ÁREA, PERÍMETRO O HIPOTENUSA DE UN TRIÁNGULO RECTÁNGULO.
def calcular_triangulo_rect():
    opciones = ["Área", "Perímetro", "Hipotenusa", "Volver"]
    opcion = mostrar_menu("TRIÁNGULO RECTÁNGULO – ¿Qué deseas calcular?", opciones)
    if opcion == 3:
        return
    cateto_a = pedir_valor("Ingresa el cateto A") # SE PIDEN LOS DOS CATETOS YA QUE SE NECESITAN PARA CUALQUIER CALCULO.
    cateto_b = pedir_valor("Ingresa el cateto B")
    if opcion == 0:
        res = triangulo_rect_area(cateto_a, cateto_b)
        mostrar_resultado("Triángulo Rectángulo", "Área", res, "cm²")
        guardar("Triángulo Rectángulo", "Área", res, "cm²")
    elif opcion == 1:
        res = triangulo_rect_perimetro(cateto_a, cateto_b)
        mostrar_resultado("Triángulo Rectángulo", "Perímetro", res, "cm")
        guardar("Triángulo Rectángulo", "Perímetro", res, "cm")
    elif opcion == 2: # HIPOTENUSA = √(cateto_a² + cateto_b²)
        res = triangulo_rect_hipotenusa(cateto_a, cateto_b)
        mostrar_resultado("Triángulo Rectángulo", "Hipotenusa", res, "cm")
        guardar("Triángulo Rectángulo", "Hipotenusa", res, "cm")


# def calcular_pentagono() → FUNCION PARA CALCULAR ÁREA, PERÍMETRO O APOTEMA DE UN PENTÁGONO REGULAR.
def calcular_pentagono():
    opciones = ["Área", "Perímetro", "Apotema", "Volver"]
    opcion = mostrar_menu("PENTÁGONO REGULAR – ¿Qué deseas calcular?", opciones)
    if opcion == 3:
        return
    lado = pedir_valor("Ingresa el lado") # UN SOLO LADO YA QUE TODOS SON IGUALES EN UN PENTÁGONO REGULAR.
    if opcion == 0:
        res = pentagono_area(lado)
        mostrar_resultado("Pentágono", "Área", res, "cm²")
        guardar("Pentágono", "Área", res, "cm²")
    elif opcion == 1:
        res = pentagono_perimetro(lado)
        mostrar_resultado("Pentágono", "Perímetro", res, "cm")
        guardar("Pentágono", "Perímetro", res, "cm")
    elif opcion == 2:
        res = pentagono_apotema(lado)
        mostrar_resultado("Pentágono", "Apotema", res, "cm")
        guardar("Pentágono", "Apotema", res, "cm")


# def calcular_rombo() → FUNCION PARA CALCULAR ÁREA, PERÍMETRO O LADO DE UN ROMBO.
def calcular_rombo():
    opciones = ["Área", "Perímetro", "Lado (desde diagonales)", "Volver"]
    opcion = mostrar_menu("ROMBO – ¿Qué deseas calcular?", opciones)
    if opcion == 3:
        return
    if opcion == 1: # PERÍMETRO SOLO NECESITA EL LADO.
        lado = pedir_valor("Ingresa el lado")
        res = rombo_perimetro(lado)
        mostrar_resultado("Rombo", "Perímetro", res, "cm")
        guardar("Rombo", "Perímetro", res, "cm")
    else: # ÁREA Y LADO DESDE DIAGONALES NECESITAN LAS DOS DIAGONALES.
        d_mayor = pedir_valor("Ingresa la diagonal mayor")
        d_menor = pedir_valor("Ingresa la diagonal menor")
        if opcion == 0:
            res = rombo_area(d_mayor, d_menor)
            mostrar_resultado("Rombo", "Área", res, "cm²")
            guardar("Rombo", "Área", res, "cm²")
        elif opcion == 2:
            res = rombo_lado(d_mayor, d_menor)
            mostrar_resultado("Rombo", "Lado", res, "cm")
            guardar("Rombo", "Lado", res, "cm")


# def calcular_trapecio() → FUNCION PARA CALCULAR ÁREA O PERÍMETRO DE UN TRAPECIO.
def calcular_trapecio():
    opciones = ["Área", "Perímetro", "Volver"]
    opcion = mostrar_menu("TRAPECIO – ¿Qué deseas calcular?", opciones)
    if opcion == 2:
        return
    base_mayor = pedir_valor("Ingresa la base mayor") # SIEMPRE SE PIDEN LAS DOS BASES.
    base_menor = pedir_valor("Ingresa la base menor")
    if opcion == 0: # ÁREA TAMBIÉN NECESITA LA ALTURA.
        altura = pedir_valor("Ingresa la altura")
        res = trapecio_area(base_mayor, base_menor, altura)
        mostrar_resultado("Trapecio", "Área", res, "cm²")
        guardar("Trapecio", "Área", res, "cm²")
    elif opcion == 1: # PERÍMETRO TAMBIÉN NECESITA LOS DOS LADOS LATERALES.
        lado_a = pedir_valor("Ingresa el lado A (lateral izquierdo)")
        lado_b = pedir_valor("Ingresa el lado B (lateral derecho)")
        res = trapecio_perimetro(base_mayor, base_menor, lado_a, lado_b)
        mostrar_resultado("Trapecio", "Perímetro", res, "cm")
        guardar("Trapecio", "Perímetro", res, "cm")


# ===================================================================================================================================================================
#  FIGURAS 3D
# ===================================================================================================================================================================

# def calcular_cubo() → FUNCION PARA CALCULAR VOLUMEN O ÁREA SUPERFICIAL DE UN CUBO.
def calcular_cubo():
    opciones = ["Volumen", "Área superficial", "Volver"]
    opcion = mostrar_menu("CUBO – ¿Qué deseas calcular?", opciones)
    if opcion == 2:
        return
    lado = pedir_valor("Ingresa el lado") # UN SOLO LADO YA QUE TODOS SON IGUALES EN UN CUBO.
    if opcion == 0:
        res = cubo_volumen(lado)
        mostrar_resultado("Cubo", "Volumen", res, "cm³")
        guardar("Cubo", "Volumen", res, "cm³")
    elif opcion == 1:
        res = cubo_area_superficial(lado)
        mostrar_resultado("Cubo", "Área superficial", res, "cm²")
        guardar("Cubo", "Área superficial", res, "cm²")


# def calcular_esfera() → FUNCION PARA CALCULAR VOLUMEN O ÁREA SUPERFICIAL DE UNA ESFERA.
def calcular_esfera():
    opciones = ["Volumen", "Área superficial", "Volver"]
    opcion = mostrar_menu("ESFERA – ¿Qué deseas calcular?", opciones)
    if opcion == 2:
        return
    radio = pedir_valor("Ingresa el radio") # SOLO SE PIDE EL RADIO.
    if opcion == 0:
        res = esfera_volumen(radio)
        mostrar_resultado("Esfera", "Volumen", res, "cm³")
        guardar("Esfera", "Volumen", res, "cm³")
    elif opcion == 1:
        res = esfera_area_superficial(radio)
        mostrar_resultado("Esfera", "Área superficial", res, "cm²")
        guardar("Esfera", "Área superficial", res, "cm²")


# def calcular_cilindro() → FUNCION PARA CALCULAR VOLUMEN O ÁREA SUPERFICIAL DE UN CILINDRO.
def calcular_cilindro():
    opciones = ["Volumen", "Área superficial", "Volver"]
    opcion = mostrar_menu("CILINDRO – ¿Qué deseas calcular?", opciones)
    if opcion == 2:
        return
    radio  = pedir_valor("Ingresa el radio de la base") # SE NECESITAN RADIO Y ALTURA PARA CUALQUIER CALCULO.
    altura = pedir_valor("Ingresa la altura")
    if opcion == 0:
        res = cilindro_volumen(radio, altura)
        mostrar_resultado("Cilindro", "Volumen", res, "cm³")
        guardar("Cilindro", "Volumen", res, "cm³")
    elif opcion == 1:
        res = cilindro_area_superficial(radio, altura)
        mostrar_resultado("Cilindro", "Área superficial", res, "cm²")
        guardar("Cilindro", "Área superficial", res, "cm²")


# def calcular_piramide() → FUNCION PARA CALCULAR VOLUMEN O ÁREA SUPERFICIAL DE UNA PIRÁMIDE CUADRANGULAR.
def calcular_piramide():
    opciones = ["Volumen", "Área superficial", "Volver"]
    opcion = mostrar_menu("PIRÁMIDE CUADRANGULAR – ¿Qué deseas calcular?", opciones)
    if opcion == 2:
        return
    lado_base = pedir_valor("Ingresa el lado de la base") # SE NECESITAN LADO DE LA BASE Y ALTURA.
    altura    = pedir_valor("Ingresa la altura")
    if opcion == 0:
        res = piramide_volumen(lado_base, altura)
        mostrar_resultado("Pirámide", "Volumen", res, "cm³")
        guardar("Pirámide", "Volumen", res, "cm³")
    elif opcion == 1:
        res = piramide_area_superficial(lado_base, altura)
        mostrar_resultado("Pirámide", "Área superficial", res, "cm²")
        guardar("Pirámide", "Área superficial", res, "cm²")


# def calcular_cono() → FUNCION PARA CALCULAR VOLUMEN, ÁREA SUPERFICIAL O GENERATRIZ DE UN CONO.
def calcular_cono():
    opciones = ["Volumen", "Área superficial", "Generatriz", "Volver"]
    opcion = mostrar_menu("CONO – ¿Qué deseas calcular?", opciones)
    if opcion == 3:
        return
    radio  = pedir_valor("Ingresa el radio de la base") # SE NECESITAN RADIO Y ALTURA PARA CUALQUIER CALCULO.
    altura = pedir_valor("Ingresa la altura")
    if opcion == 0:
        res = cono_volumen(radio, altura)
        mostrar_resultado("Cono", "Volumen", res, "cm³")
        guardar("Cono", "Volumen", res, "cm³")
    elif opcion == 1:
        res = cono_area_superficial(radio, altura)
        mostrar_resultado("Cono", "Área superficial", res, "cm²")
        guardar("Cono", "Área superficial", res, "cm²")
    elif opcion == 2: # GENERATRIZ = LÍNEA DESDE LA PUNTA HASTA EL BORDE DE LA BASE.
        res = cono_generatriz(radio, altura)
        mostrar_resultado("Cono", "Generatriz", res, "cm")
        guardar("Cono", "Generatriz", res, "cm")


# def calcular_prisma() → FUNCION PARA CALCULAR VOLUMEN O ÁREA SUPERFICIAL DE UN PRISMA TRIANGULAR.
def calcular_prisma():
    opciones = ["Volumen", "Área superficial", "Volver"]
    opcion = mostrar_menu("PRISMA TRIANGULAR – ¿Qué deseas calcular?", opciones)
    if opcion == 2:
        return
    base       = pedir_valor("Ingresa la base del triángulo")
    altura_tri = pedir_valor("Ingresa la altura del triángulo")
    longitud   = pedir_valor("Ingresa la longitud (profundidad) del prisma") # QUÉ TAN LARGO ES EL PRISMA.
    if opcion == 0:
        res = prisma_volumen(base, altura_tri, longitud)
        mostrar_resultado("Prisma Triangular", "Volumen", res, "cm³")
        guardar("Prisma Triangular", "Volumen", res, "cm³")
    elif opcion == 1: # ÁREA SUPERFICIAL TAMBIÉN NECESITA LOS DOS LADOS DEL TRIÁNGULO.
        lado_a = pedir_valor("Ingresa el lado A del triángulo")
        lado_b = pedir_valor("Ingresa el lado B del triángulo")
        res = prisma_area_superficial(base, altura_tri, longitud, lado_a, lado_b)
        mostrar_resultado("Prisma Triangular", "Área superficial", res, "cm²")
        guardar("Prisma Triangular", "Área superficial", res, "cm²")


# ===================================================================================================================================================================
#  LISTAS DE FIGURAS DISPONIBLES
#  CADA ELEMENTO ES UNA TUPLA: ("Nombre", funcion_a_llamar)
#  ESTO PERMITE AGREGAR NUEVAS FIGURAS FÁCILMENTE EN EL FUTURO.
# ===================================================================================================================================================================

FIGURAS_2D = [
    ("Cuadrado",             calcular_cuadrado),    # TUPLA: NOMBRE + FUNCIÓN
    ("Círculo",              calcular_circulo),
    ("Triángulo Equilátero", calcular_triangulo_eq),
    ("Triángulo Rectángulo", calcular_triangulo_rect),
    ("Pentágono",            calcular_pentagono),
    ("Rombo",                calcular_rombo),
    ("Trapecio",             calcular_trapecio),
]

FIGURAS_3D = [
    ("Cubo",              calcular_cubo),           # TUPLA: NOMBRE + FUNCIÓN
    ("Esfera",            calcular_esfera),
    ("Cilindro",          calcular_cilindro),
    ("Pirámide",          calcular_piramide),
    ("Cono",              calcular_cono),
    ("Prisma Triangular", calcular_prisma),
]


# def menu_figuras() → FUNCION QUE CONTROLA LA NAVEGACION ENTRE FIGURAS.
# RECIBE: lista_figuras (LISTA DE TUPLAS CON NOMBRE Y FUNCION DE CADA FIGURA) Y titulo (TITULO DEL MENÚ).
def menu_figuras(lista_figuras, titulo):
    nombres = [f[0] for f in lista_figuras] + ["Volver al menú principal"] # EXTRAE LOS NOMBRES Y AGREGA "Volver".
    en_menu = True # VARIABLE DE CONTROL DEL BUCLE PRINCIPAL. (TRUE = SEGUIMOS EN EL MENÚ DE FIGURAS).
    while en_menu: # BUCLE PRINCIPAL: SE REPITE MIENTRAS EL USUARIO NO ELIJA "Volver al menú principal".
        opcion = mostrar_menu(titulo, nombres) # MUESTRA EL MENÚ Y GUARDA LA OPCION ELEGIDA.
        if opcion == len(lista_figuras): # SI ELIGIÓ LA ÚLTIMA OPCIÓN = "Volver al menú principal".
            en_menu = False # CAMBIA A FALSE → SALE DEL BUCLE PRINCIPAL.
        else:
            en_figura = True # VARIABLE DE CONTROL DEL BUCLE INTERNO. (TRUE = SEGUIMOS EN LA MISMA FIGURA).
            while en_figura: # BUCLE INTERNO: SE REPITE MIENTRAS EL USUARIO QUIERA CALCULAR EN LA MISMA FIGURA.
                lista_figuras[opcion][1]() # LLAMA LA FUNCIÓN DE LA FIGURA ELEGIDA. ([opcion]=POSICION, [1]=FUNCIÓN).
                continuar = mostrar_menu( # MUESTRA EL MENÚ DE "¿Qué deseas hacer?" Y GUARDA LA OPCION.
                    "¿Qué deseas hacer?",
                    ["Calcular otra cosa en esta figura",
                     "Elegir otra figura",
                     "Volver al menú principal"]
                )
                if continuar == 0:    # ELIGIÓ "Calcular otra cosa en esta figura"
                    pass              # pass → NO HACE NADA, VUELVE AL INICIO DEL while en_figura.
                elif continuar == 1:  # ELIGIÓ "Elegir otra figura"
                    en_figura = False # SALE DEL while en_figura → VUELVE AL while en_menu.
                else:                 # ELIGIÓ "Volver al menú principal"
                    en_figura = False # SALE DEL while en_figura.
                    en_menu = False   # SALE DEL while en_menu → TERMINA LA FUNCIÓN.


# def menu_principal() → FUNCIÓN DE ENTRADA DEL PROGRAMA.
# PREGUNTA SI TRABAJAR CON FIGURAS 2D, 3D O SALIR.
# AL SALIR MUESTRA EL HISTORIAL COMPLETO DE LA SESIÓN.
def menu_principal():
    print("\n" + "=" * 55)
    print("\n      BIENVENIDO A LA CALCULADORA GEOMÉTRICA")

    en_programa = True # VARIABLE DE CONTROL: TRUE = EL PROGRAMA SIGUE CORRIENDO.
    while en_programa: # SE REPITE HASTA QUE EL USUARIO ELIJA "Salir".
        opcion = mostrar_menu(
            "¿Con qué tipo de figura deseas trabajar?",
            ["Figuras 2D", "Figuras 3D", "Salir"]
        )
        if opcion == 0:   # ELIGIÓ FIGURAS 2D
            menu_figuras(FIGURAS_2D, "FIGURAS 2D – Elige una figura")
        elif opcion == 1: # ELIGIÓ FIGURAS 3D
            menu_figuras(FIGURAS_3D, "FIGURAS 3D – Elige una figura")
        else:             # ELIGIÓ SALIR
            en_programa = False # ROMPE EL BUCLE → EL PROGRAMA TERMINA.

    mostrar_historial(historial) # AL SALIR MUESTRA TODO LO CALCULADO EN LA SESIÓN.
    print("\n  ¡Hasta luego!\n")


# ===================================================================================================================================================================
# INICIO DEL PROGRAMA → ESTA LÍNEA LLAMA A menu_principal() PARA ARRANCAR TODO.
# ===================================================================================================================================================================
menu_principal()