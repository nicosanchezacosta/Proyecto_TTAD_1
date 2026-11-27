import json

with open('data.json', 'r', encoding='utf-8') as archivo:
    datos = json.load(archivo)

ventas = datos['ventas']

print("Número de ventas:", len(ventas))

total_facturado = 0

for venta in ventas:
    total_facturado += venta['cantidad'] * venta['precio_unitario']

print("Total facturado:", total_facturado, "€")
ventas_por_categoria = {}

for venta in ventas:
    categoria = venta['categoria']
    importe = venta['cantidad'] * venta['precio_unitario']

    if categoria not in ventas_por_categoria:
        ventas_por_categoria[categoria] = 0

    ventas_por_categoria[categoria] += importe

print("\nFacturación por categoría:")

for categoria, total in ventas_por_categoria.items():
    print(categoria, ":", total, "€")
    unidades_por_producto = {}

for venta in ventas:
    producto = venta['producto']
    cantidad = venta['cantidad']

    if producto not in unidades_por_producto:
        unidades_por_producto[producto] = 0

    unidades_por_producto[producto] += cantidad

producto_mas_vendido = max(unidades_por_producto, key=unidades_por_producto.get)

print("\nProducto más vendido:", producto_mas_vendido)
print("Unidades vendidas:", unidades_por_producto[producto_mas_vendido])