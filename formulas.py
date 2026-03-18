# formulas.py ES EL ARCHIVO DE FÓRMULAS GEOMÉTRICAS.
# NO SE USA NINGUNA LIBRERÍA EXTERNA. PI Y RAÍZ SE DEFINEN MANUALMENTE.

# ===================================================================================================================================================================
#  CONSTANTES Y FUNCIONES UTILITARIAS
# ===================================================================================================================================================================

PI = 3.14159265358979 # CONSTANTE PI. SE DEFINE MANUALMENTE SIN USAR import math.


# def raiz() → FUNCION PARA CALCULAR LA RAÍZ CUADRADA SIN USAR import math.
# MÉTODO UTILIZADO: NEWTON-RAPHSON (APROXIMACIÓN ITERATIVA).
# RECIBE: numero (EL NÚMERO AL QUE SE LE CALCULA LA RAÍZ).
def raiz(numero):
    if numero < 0: # LA RAÍZ DE UN NÚMERO NEGATIVO NO EXISTE EN NÚMEROS REALES.
        return -1  # RETORNA -1 COMO VALOR CENTINELA (INDICADOR DE ERROR).
    if numero == 0: # LA RAÍZ DE 0 ES 0.
        return 0
    estimado = numero / 2.0 # PUNTO DE PARTIDA: LA MITAD DEL NÚMERO.
    seguir = True # VARIABLE DE CONTROL DEL BUCLE.
    while seguir: # SE REPITE HASTA QUE LA APROXIMACIÓN SEA SUFICIENTEMENTE PRECISA.
        nuevo = (estimado + numero / estimado) / 2.0 # FÓRMULA DE NEWTON-RAPHSON: NUEVA APROXIMACIÓN.
        diferencia = nuevo - estimado # CALCULA QUÉ TAN DIFERENTE ES LA NUEVA APROXIMACIÓN.
        if diferencia < 0: # SI LA DIFERENCIA ES NEGATIVA, LA CONVIERTE A POSITIVA.
            diferencia = diferencia * -1
        if diferencia < 0.000001: # SI LA DIFERENCIA ES MUY PEQUEÑA, LA APROXIMACIÓN ES SUFICIENTEMENTE PRECISA.
            seguir = False # CAMBIA A FALSE → SALE DEL BUCLE.
        estimado = nuevo # ACTUALIZA EL ESTIMADO CON LA NUEVA APROXIMACIÓN.
    return estimado # RETORNA LA RAÍZ CUADRADA APROXIMADA.


# ===================================================================================================================================================================
#  FIGURAS 2D
# ===================================================================================================================================================================

# CUADRADO → SOLO NECESITA UN LADO YA QUE TODOS SON IGUALES.
def cuadrado_area(lado):
    return lado ** 2 # ÁREA = lado² 

def cuadrado_perimetro(lado):
    return 4 * lado # PERÍMETRO = 4 × lado


# CÍRCULO → SOLO NECESITA EL RADIO.
def circulo_area(radio):
    return PI * radio ** 2 # ÁREA = π × radio²

def circulo_perimetro(radio): # CIRCUNFERENCIA = 2 × π × radio
    return 2 * PI * radio


# TRIÁNGULO EQUILÁTERO → SOLO NECESITA UN LADO YA QUE LOS 3 SON IGUALES.
def triangulo_eq_area(lado):
    return (raiz(3) / 4) * lado ** 2 # ÁREA = (√3 / 4) × lado²

def triangulo_eq_perimetro(lado):
    return 3 * lado # PERÍMETRO = 3 × lado

def triangulo_eq_altura(lado):
    return (raiz(3) / 2) * lado # ALTURA = (√3 / 2) × lado


# TRIÁNGULO RECTÁNGULO → NECESITA LOS DOS CATETOS.
def triangulo_rect_hipotenusa(cateto_a, cateto_b):
    return raiz(cateto_a ** 2 + cateto_b ** 2) # HIPOTENUSA = √(cateto_a² + cateto_b²) → TEOREMA DE PITÁGORAS.

def triangulo_rect_area(cateto_a, cateto_b):
    return (cateto_a * cateto_b) / 2 # ÁREA = (cateto_a × cateto_b) / 2

def triangulo_rect_perimetro(cateto_a, cateto_b):
    hip = triangulo_rect_hipotenusa(cateto_a, cateto_b) # CALCULA LA HIPOTENUSA PRIMERO.
    return cateto_a + cateto_b + hip # PERÍMETRO = cateto_a + cateto_b + hipotenusa


# PENTÁGONO REGULAR → SOLO NECESITA UN LADO YA QUE TODOS SON IGUALES.
def pentagono_area(lado):
    return (lado ** 2 * raiz(25 + 10 * raiz(5))) / 4 # ÁREA = (lado² × √(25 + 10√5)) / 4

def pentagono_perimetro(lado):
    return 5 * lado # PERÍMETRO = 5 × lado

def pentagono_apotema(lado):
    tan_36 = 0.72654253 # tan(36°) → VALOR FIJO CALCULADO MANUALMENTE SIN import math.
    return lado / (2 * tan_36) # APOTEMA = lado / (2 × tan(36°))


# ROMBO → NECESITA LAS DOS DIAGONALES PARA ÁREA Y LADO. SOLO EL LADO PARA PERÍMETRO.
def rombo_area(diagonal_mayor, diagonal_menor):
    return (diagonal_mayor * diagonal_menor) / 2 # ÁREA = (diagonal_mayor × diagonal_menor) / 2

def rombo_perimetro(lado):
    return 4 * lado # PERÍMETRO = 4 × lado

def rombo_lado(diagonal_mayor, diagonal_menor):
    return raiz((diagonal_mayor / 2) ** 2 + (diagonal_menor / 2) ** 2) # LADO = √((d_mayor/2)² + (d_menor/2)²)


# TRAPECIO → NECESITA LAS DOS BASES. ÁREA TAMBIÉN NECESITA ALTURA. PERÍMETRO TAMBIÉN NECESITA LOS LADOS LATERALES.
def trapecio_area(base_mayor, base_menor, altura):
    return ((base_mayor + base_menor) * altura) / 2 # ÁREA = ((base_mayor + base_menor) × altura) / 2

def trapecio_perimetro(base_mayor, base_menor, lado_a, lado_b):
    return base_mayor + base_menor + lado_a + lado_b # PERÍMETRO = SUMA DE LOS 4 LADOS


# ===================================================================================================================================================================
#  FIGURAS 3D
# ===================================================================================================================================================================

# CUBO → SOLO NECESITA UN LADO YA QUE TODOS SON IGUALES.
def cubo_volumen(lado):
    return lado ** 3 # VOLUMEN = lado³

def cubo_area_superficial(lado):
    return 6 * lado ** 2 # ÁREA SUPERFICIAL = 6 × lado²


# ESFERA → SOLO NECESITA EL RADIO.
def esfera_volumen(radio):
    return (4 / 3) * PI * radio ** 3 # VOLUMEN = (4/3) × π × radio³

def esfera_area_superficial(radio):
    return 4 * PI * radio ** 2 # ÁREA SUPERFICIAL = 4 × π × radio²


# CILINDRO → NECESITA EL RADIO Y LA ALTURA.
def cilindro_volumen(radio, altura):
    return PI * radio ** 2 * altura # VOLUMEN = π × radio² × altura

def cilindro_area_superficial(radio, altura):
    return 2 * PI * radio * (radio + altura) # ÁREA SUPERFICIAL = 2πr(radio + altura)


# PIRÁMIDE CUADRANGULAR → NECESITA EL LADO DE LA BASE Y LA ALTURA.
def piramide_volumen(lado_base, altura):
    return (lado_base ** 2 * altura) / 3 # VOLUMEN = (lado² × altura) / 3

def piramide_area_superficial(lado_base, altura):
    apotema_lateral = raiz((lado_base / 2) ** 2 + altura ** 2) # APOTEMA LATERAL = √((lado/2)² + altura²)
    base = lado_base ** 2 # ÁREA DE LA BASE CUADRADA.
    caras = 4 * (lado_base * apotema_lateral / 2) # ÁREA DE LAS 4 CARAS TRIANGULARES.
    return base + caras # ÁREA SUPERFICIAL = BASE + 4 CARAS.


# CONO → NECESITA EL RADIO Y LA ALTURA.
def cono_volumen(radio, altura):
    return (1 / 3) * PI * radio ** 2 * altura # VOLUMEN = (1/3) × π × radio² × altura

def cono_area_superficial(radio, altura):
    generatriz = raiz(radio ** 2 + altura ** 2) # GENERATRIZ = √(radio² + altura²)
    return PI * radio * (radio + generatriz) # ÁREA SUPERFICIAL = π × radio × (radio + generatriz)

def cono_generatriz(radio, altura):
    return raiz(radio ** 2 + altura ** 2) # GENERATRIZ = LÍNEA DESDE LA PUNTA HASTA EL BORDE DE LA BASE. √(radio² + altura²)


# PRISMA TRIANGULAR → NECESITA BASE Y ALTURA DEL TRIÁNGULO, LONGITUD DEL PRISMA Y LOS DOS LADOS LATERALES.
def prisma_volumen(base_triangulo, altura_triangulo, longitud):
    area_base = (base_triangulo * altura_triangulo) / 2 # ÁREA DEL TRIÁNGULO BASE = (base × altura) / 2
    return area_base * longitud # VOLUMEN = ÁREA BASE × LONGITUD DEL PRISMA.

def prisma_area_superficial(base_triangulo, altura_triangulo, longitud, lado_a, lado_b):
    area_base = (base_triangulo * altura_triangulo) / 2 # ÁREA DEL TRIÁNGULO BASE.
    perimetro_base = base_triangulo + lado_a + lado_b # PERÍMETRO DEL TRIÁNGULO BASE.
    return 2 * area_base + perimetro_base * longitud # ÁREA SUPERFICIAL = 2 BASES + CARAS LATERALES.