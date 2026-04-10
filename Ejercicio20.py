#Prueba de istitle y title

primerNombre = input("Nombre: ")
apellido = input("Apellido: ")
nombreCompleto = f"{primerNombre} {apellido}"

print()
print(f"¿El formato del método title() se ha aplicado? {nombreCompleto.istitle()}")
print(f"Aplicando el método title(): {nombreCompleto.title()}")

print(f"Volvemos a imprimir el nombre: { nombreCompleto}")
print()
nombreCompleto = nombreCompleto.title()
print(f"¿El formato del método title() se ha aplicado?: {nombreCompleto.istitle()}")
print(f"Se ha aplicado el metodo title() de manera permanente: {nombreCompleto}")
