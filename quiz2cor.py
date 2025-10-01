numero_meses=int(input(" Indique el numero de meses que desea analizar "))

total_gastos=0
mayor=0
menor=0
mes_mayor=0
mes_menor=0
for i in range (1,numero_meses+1):
    gasto=float(input(f"Ingrese el gasto del mes{i}: "))
    total_gastos += gasto

    if i == 1:
        mayor = gasto
        menor = gasto
        mes_mayor = i
        mes_menor = i

    else:
        if gasto > mayor:
            mayor = gasto
            mes_mayor = i
        if gasto < menor:
            menor = gasto
            mes_menor = i
promedio_gastos=total_gastos/numero_meses
diferencia= mayor-menor 
print("sus resultados son:")
print("El gasto total es:", total_gastos)
print("El promedio de gastos mensuales es:", promedio_gastos)
print("El mes con mayor gasto es:", mes_mayor, "con:", mayor)
print("El mes con menor gasto es:", mes_menor, "con:", menor)
print("La diferencia entre mayor y menor gasto es:", diferencia)
