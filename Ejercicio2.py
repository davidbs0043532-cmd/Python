mensaje = "Hola,"

mensaje += " soy David,"

mensaje2 = " ¿Qué tal?"

print(mensaje + mensaje2)

buscar_subcadena = mensaje.find("David")
print(buscar_subcadena)

extraer_subcadena = mensaje2[1:10]
print(extraer_subcadena)

print("Voy a comparar")

print(mensaje == mensaje2)
