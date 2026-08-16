# ==========================================
# Programa de Cálculo de Errores
# ==========================================

print("====================================")
print(" PROGRAMA DE CÁLCULO DE ERRORES")
print("====================================")

# Unidad de medida
unidad = input("Ingrese la unidad de medida (ej. cm, m, kg, s): ")

# Cantidad de datos
n = int(input("Ingrese la cantidad de datos: "))

# Captura de datos
datos = []

for i in range(n):
    valor = float(input(f"Ingrese el dato {i+1}: "))
    datos.append(valor)

# Valor promedio
promedio = sum(datos) / n

# Tipo de desviación estándar
print("\nSeleccione el tipo de desviación estándar:")
print("1. Poblacional")
print("2. Muestral")
opcion = input("Opción: ")

if opcion == "1":
    varianza = sum((x - promedio) ** 2 for x in datos) / n
else:
    if n > 1:
        varianza = sum((x - promedio) ** 2 for x in datos) / (n - 1)
    else:
        varianza = 0

desviacion = math.sqrt(varianza)

# Valor verdadero o teórico
print("\nCálculo del error")
valor_real = float(input("Ingrese el valor verdadero (teórico): "))

# Error relativo y porcentual
error_relativo = abs(promedio - valor_real) / abs(valor_real)
error_porcentual = error_relativo * 100

# Resultados
print("\n=========== RESULTADOS ===========")
print(f"Cantidad de datos      : {n}")
print(f"Valor promedio         : {promedio:.5f} {unidad}")
print(f"Desviación estándar    : {desviacion:.5f} {unidad}")
print(f"Error relativo         : {error_relativo:.6f}")
print(f"Error porcentual       : {error_porcentual:.2f} %")
print("=================================")