# menus.py ES EL ARCHIVO DE INTERFAZ Y COMUNICACION CON EL USUARIO.
# CONTIENE FUNCIONES PARA: MOSTRAR MENÚS, PEDIR VALORES, MOSTRAR RESULTADOS E HISTORIAL.

#  FUNCIONES DE INTERFAZ
# def separador() → FUNCION PARA IMPRIMIR UNA LÍNEA SEPARADORA Y UN TÍTULO OPCIONAL.
def separador(titulo=""): # titulo="" → SI NO SE PASA UN TÍTULO, SE IMPRIME SOLO LA LÍNEA SEPARADORA.
    print("\n" + "=" * 55) # IMPRIME UNA LÍNEA DE "=" PARA SEPARAR SECCIONES VISUALMENTE.
    if titulo: # SI SE PASÓ UN TÍTULO, LO IMPRIME ENTRE DOS LÍNEAS.
        print(f"  {titulo}") # IMPRIME EL TÍTULO CON SANGRÍA.
        print("=" * 55) # IMPRIME LA LÍNEA DE CIERRE DEL TÍTULO.


# def mostrar_menu() → FUNCION PARA MOSTRAR UN MENÚ NUMERADO Y RETORNAR LA OPCIÓN ELEGIDA (BASE 0).
# RECIBE: titulo (TEXTO DEL ENCABEZADO) Y opciones (LISTA DE OPCIONES A MOSTRAR).
def mostrar_menu(titulo, opciones):
    separador(titulo) # LLAMA separador() PARA IMPRIMIR EL TÍTULO DEL MENÚ.
    for i, opcion in enumerate(opciones, 1): # enumerate() → RECORRE LA LISTA AGREGANDO UN NÚMERO A CADA OPCIÓN EMPEZANDO EN 1.
        print(f"  {i}. {opcion}") # IMPRIME CADA OPCIÓN CON SU NÚMERO.
    print("=" * 55) # LÍNEA DE CIERRE DEL MENÚ.
    entrada_valida = False # VARIABLE DE CONTROL: FALSE = AÚN NO SE HA INGRESADO UN VALOR VÁLIDO.
    resultado = 0 # VARIABLE PARA GUARDAR LA OPCIÓN ELEGIDA.
    while not entrada_valida: # SE REPITE HASTA QUE EL USUARIO INGRESE UNA OPCIÓN VÁLIDA.
        try: # try → INTENTA EJECUTAR EL BLOQUE. SI HAY ERROR LO CAPTURA EL except.
            eleccion = int(input("  Elige una opción: ")) # PIDE UN NÚMERO AL USUARIO Y LO CONVIERTE A ENTERO.
            if 1 <= eleccion <= len(opciones): # VERIFICA QUE LA OPCIÓN ESTÉ DENTRO DEL RANGO VÁLIDO.
                resultado = eleccion - 1 # CONVIERTE A BASE 0. (EJ: USUARIO ELIGE 1 → resultado = 0).
                entrada_valida = True # CAMBIA A TRUE → SALE DEL BUCLE.
            else:
                print(f"  [ERROR] Elige entre 1 y {len(opciones)}.") # ERROR SI LA OPCIÓN ESTÁ FUERA DEL RANGO.
        except ValueError: # CAPTURA EL ERROR SI EL USUARIO INGRESA ALGO QUE NO ES UN NÚMERO.
            print("  [ERROR] Debes ingresar un número entero.")
    return resultado # RETORNA LA OPCIÓN ELEGIDA EN BASE 0.


# def pedir_valor() → FUNCION PARA PEDIR UN NÚMERO FLOTANTE POSITIVO AL USUARIO CON VALIDACIÓN.
# RECIBE: mensaje (TEXTO QUE SE MUESTRA AL USUARIO PARA PEDIR EL VALOR).
def pedir_valor(mensaje):
    entrada_valida = False # VARIABLE DE CONTROL: FALSE = AÚN NO SE HA INGRESADO UN VALOR VÁLIDO.
    valor = 0.0 # VARIABLE PARA GUARDAR EL VALOR INGRESADO.
    while not entrada_valida: # SE REPITE HASTA QUE EL USUARIO INGRESE UN VALOR VÁLIDO.
        try:
            raw = input(f"  {mensaje}: ").strip().replace(",", ".") # .strip() → ELIMINA ESPACIOS. | .replace() → CAMBIA "," POR "." PARA DECIMALES.
            valor = float(raw) # CONVIERTE EL TEXTO A NÚMERO DECIMAL.
            if valor <= 0: # VERIFICA QUE EL VALOR SEA MAYOR QUE 0.
                print("  [ERROR] El valor debe ser mayor que 0.")
            else:
                entrada_valida = True # CAMBIA A TRUE → SALE DEL BUCLE.
        except ValueError: # CAPTURA EL ERROR SI EL USUARIO INGRESA ALGO QUE NO ES UN NÚMERO.
            print("  [ERROR] Ingresa un número válido.")
    return valor # RETORNA EL VALOR INGRESADO.


# def mostrar_resultado() → FUNCION PARA MOSTRAR EL RESULTADO DE UN CÁLCULO EN PANTALLA.
# RECIBE: figura, calculo, resultado, unidad.
def mostrar_resultado(figura, calculo, resultado, unidad):
    separador() # IMPRIME UNA LÍNEA SEPARADORA SIN TÍTULO.
    print(f"  📐 Figura  : {figura}")             # NOMBRE DE LA FIGURA CALCULADA.
    print(f"  🔢 Cálculo : {calculo}")             # TIPO DE CÁLCULO REALIZADO.
    print(f"  ✅ Resultado: {resultado:.2f} {unidad}") # RESULTADO CON 2 DECIMALES Y SU UNIDAD. (.2f = 2 DECIMALES).
    print("=" * 55) # LÍNEA DE CIERRE.


# def mostrar_historial() → FUNCION PARA MOSTRAR EL RESUMEN DE TODOS LOS CÁLCULOS DE LA SESIÓN.
# RECIBE: historial (LISTA DE DICCIONARIOS CON LOS CÁLCULOS REALIZADOS).
def mostrar_historial(historial):
    separador("RESUMEN DE LA SESIÓN") # IMPRIME EL TÍTULO DEL RESUMEN.
    if not historial: # SI LA LISTA ESTÁ VACÍA → NO SE REALIZÓ NINGÚN CÁLCULO.
        print("  No se realizó ningún cálculo.")
    else:
        for i, registro in enumerate(historial, 1): # RECORRE LA LISTA Y NUMERA CADA REGISTRO DESDE 1.
            print(f"  {i}. [{registro['figura']}] {registro['calculo']}: "
                  f"{registro['resultado']:.2f} {registro['unidad']}") # IMPRIME CADA REGISTRO DEL HISTORIAL.
    print("=" * 55) # LÍNEA DE CIERRE.