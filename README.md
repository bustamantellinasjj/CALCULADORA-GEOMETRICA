# CALCULADORA-GEOMETRICA

Calculadora geométrica desarrollada en Python que permite calcular propiedades de figuras en 2D y 3D, como área, perímetro, volumen y más, sin usar librerías externas como `math`.

---

## 📁 Estructura del proyecto

```
📁 CALCULADORA-GEOMETRICA
    ├── CALCULADORA.py   → Archivo principal. Controla el flujo del programa.
    ├── formulas.py      → Contiene todas las fórmulas geométricas (32 funciones).
    └── menus.py         → Contiene las funciones de interfaz y comunicación con el usuario.
```

---

## 📐 Figuras disponibles

### 2D
| Figura | Cálculos disponibles |
|---|---|
| Cuadrado | Área, Perímetro |
| Círculo | Área, Perímetro |
| Triángulo Equilátero | Área, Perímetro, Altura |
| Triángulo Rectángulo | Área, Perímetro, Hipotenusa |
| Pentágono | Área, Perímetro, Apotema |
| Rombo | Área, Perímetro, Lado |
| Trapecio | Área, Perímetro |

### 3D
| Figura | Cálculos disponibles |
|---|---|
| Cubo | Volumen, Área superficial |
| Esfera | Volumen, Área superficial |
| Cilindro | Volumen, Área superficial |
| Pirámide | Volumen, Área superficial |
| Cono | Volumen, Área superficial, Generatriz |
| Prisma Triangular | Volumen, Área superficial |

---

## ⚙️ ¿Cómo funciona?

1. El programa pregunta si deseas trabajar con figuras **2D** o **3D**.
2. Se muestra la lista de figuras disponibles.
3. Se elige la figura y el tipo de cálculo.
4. Se ingresan los valores mínimos necesarios.
5. Se muestra el resultado.
6. Al salir, se muestra un **resumen completo** de todos los cálculos realizados en la sesión.

---

##  ¿Cómo ejecutarlo?

1. Clona o descarga el repositorio.
2. Asegúrate de tener los **3 archivos en la misma carpeta**.
3. Ejecuta el archivo principal:

```bash
python CALCULADORA.py
```

---

##  Detalles técnicos

- **Lenguaje:** Python 3
- **Librerías externas:** Ninguna
- **PI** definida manualmente: `3.14159265358979`
- **Raíz cuadrada** calculada con el método **Newton-Raphson**
- **32 fórmulas** definidas en `formulas.py`
- **Historial** de cálculos guardado como lista de diccionarios
