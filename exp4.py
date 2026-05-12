import numpy as np
import pandas as pd

# Punto de evaluación y pasos 'h'
punto_eval = 2.0
valores_h = [0.5, 0.1, 0.05, 0.01, 0.005, 0.001]

# Derivada analítica exacta: Para f(x)=e^x, tanto f'(2) como f''(2) equivalen a e^2
val_exacto = np.exp(punto_eval)

# Arreglos para almacenar los cálculos de la tabla
lista_d1_6 = []
lista_d2_8 = []
lista_err1_6 = []
lista_err2_8 = []

for h in valores_h:
    # Evaluaciones con precisión de 6 decimales (primera derivada)
    f_avanza_6 = round(np.exp(punto_eval + h), 6)
    f_retrocede_6 = round(np.exp(punto_eval - h), 6)
    
    # Evaluaciones con precisión de 8 decimales (segunda derivada)
    f_avanza_8 = round(np.exp(punto_eval + h), 8)
    f_centro_8 = round(np.exp(punto_eval), 8)
    f_retrocede_8 = round(np.exp(punto_eval - h), 8)
    
    # Diferencias finitas centrales
    d1_aprox = (f_avanza_6 - f_retrocede_6) / (2 * h)
    d2_aprox = (f_avanza_8 - 2 * f_centro_8 + f_retrocede_8) / (h**2)
    
    # Errores relativos porcentuales
    err_porc_1 = abs((d1_aprox - val_exacto) / val_exacto) * 100
    err_porc_2 = abs((d2_aprox - val_exacto) / val_exacto) * 100
    
    # Agregamos los resultados a las listas (redondeando el resultado final)
    lista_d1_6.append(round(d1_aprox, 6))
    lista_d2_8.append(round(d2_aprox, 8))
    lista_err1_6.append(err_porc_1)
    lista_err2_8.append(err_porc_2)

# Construcción del DataFrame (manteniendo las etiquetas solicitadas intactas)
df_ejercicio1 = pd.DataFrame({
    'h': valores_h,
    "f'(2) 6decimales": lista_d1_6,
    "f''(2) 8decimales": lista_d2_8,
    "error % 6 decimales": lista_err1_6,
    "error % 8 decimales": lista_err2_8
})

# Despliegue de resultados
print("REPORTE DE DERIVADAS Y ERRORES PORCENTUALES:")
print("=" * 80)
print(df_ejercicio1.to_string(index=False))
print("\n\n")


# EJERCICIO 2

# Datos iniciales de x proporcionados
arreglo_x = np.array([1.5, 1.9, 2.1, 2.4, 2.6, 3.1])

# Generación de datos en y asumiendo f(x) = e^x
arreglo_y = np.exp(arreglo_x)

# Visualización de los datos base
df_ejercicio2 = pd.DataFrame({'x': arreglo_x, 'f(x)': arreglo_y})
print("INFORMACIÓN DE LOS DATOS GENERADOS:")
print("=" * 35)
print(df_ejercicio2.to_string(index=False))
print("\n")

# Punto de interés para aproximar las derivadas
x_requerido = 2.25

# Identificación de los 3 nodos más próximos al punto solicitado
diferencias = np.abs(arreglo_x - x_requerido)
posiciones = np.argsort(diferencias)[:3]

# Extracción de los nodos seleccionados
x_optimos = arreglo_x[posiciones]
y_optimos = arreglo_y[posiciones]

print("NODOS ELEGIDOS PARA LA INTERPOLACIÓN:")
print("=" * 35)
print(f"Coordenadas x: {x_optimos}")
print(f"Coordenadas y: {y_optimos}\n")

# Interpolación cuadrática (polinomio de 2do grado: ax^2 + bx + c)
coefs = np.polyfit(x_optimos, y_optimos, 2)
A, B, C = coefs

# Evaluación analítica de las derivadas del polinomio generado en x = 2.25
d1_interpolada = 2 * A * x_requerido + B
d2_interpolada = 2 * A

print("CÁLCULO DE LAS DERIVADAS APROXIMADAS:")
print("=" * 35)
print(f"Aproximación f'(2.25)  = {d1_interpolada:.6f}")
print(f"Aproximación f''(2.25) = {d2_interpolada:.6f}")

# Comprobación de calidad frente al valor real
solucion_analitica = np.exp(x_requerido)
print(f"\n* Referencia: El valor analítico exacto en x=2.25 para f(x)=e^x es {solucion_analitica:.6f}")
