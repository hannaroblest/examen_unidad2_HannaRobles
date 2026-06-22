#======================================================================
#                       SISTEMA DE COMISIONES
#======================================================================
print("========SISTEMA DE COMISIONES==========")

#numero de ventas
numero_de_ventas = int(input("¿Cuantas ventas vas a registrar?"))

#lista para guardar los datos de venta
vendedores = []
montos =[]
porcentajes = []
comisiones = []

total_ventas = 0
total_comisiones = 0

venta_mayor = 0
vendedor_mayor = "nombre"

#registro de las ventas
for i in range(1, numero_de_ventas + 1):
    print(f"---venta {i}----")

nombre = input("nombre del vendedor: ")
monto = float(input("monto de venta: "))

while monto <=0:
    print("error, el monto debe ser mayor a 0")
    monto = float(input("monto de la venta: "))

#porsentajes de comision
if monto > 500:
    porcentaje = 0.03
elif monto <= 1999.99:
    porcentaje = 0.05
elif monto <= 4999.99:
    porcentaje = 0.08
else:
    monto < 5000
    porcentaje = 0.12

comision = monto * porcentaje/100

total_ventas = total_ventas + monto
total_comisiones = total_comisiones + comision

if monto > venta_mayor:
    venta_mayor = monto
    vendedor_mayor = nombre

print("REPORTE DE VENTAS")
print("----------------------------------------------")
print(" NOMBRE    VENTA     COMISION")


print("--------------------------------------------------------------")
print("total de ventas: $", total_ventas)
print("total de comisiones: $", total_comisiones)
print("venta mas alta: ", vendedor_mayor)
