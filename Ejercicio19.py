#Prueba de rstrip y lstrip
print("rstrip")
cadena = "\t Hola David \n"
print(cadena)

cadena = cadena.rstrip("id \t\n")
print(cadena)
print("lstrip")
cadena = "\t Hola David \n"
print(cadena)

cadena = cadena.lstrip("Hol \t\n")
print(cadena)
