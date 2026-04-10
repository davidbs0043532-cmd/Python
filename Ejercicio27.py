string = "Hola soy David"

resultado = 0

empiezaPor = "Ejemplos: "
terminaPor = "Termina por: "

print(f"\n {empiezaPor.rjust(50,'=')}")

resultado = string.startswith("H")
print(f"\n{string} comienza con la subcadena H: {resultado}")

resultado = string.startswith("h")
print(f"\n{string} comienza con la subcadena h: {resultado}")

resultado = string.startswith("Hola")
print(f"\n{string} comienza con la subcadena Hola: {resultado}")

resultado = string.startswith("soy", 5)
print(f"\n{string} comienza con la subcadena soy, desde la posición 5: {resultado}")

resultado = string.startswith("soy", 5,8)
print(f"\n{string} comienza con la subcadena soy, desde la posición 5 hasta la posición 8: {resultado}")

resultado = string.startswith("soy", 100,100)
print(f"\n{string} comienza con la subcadena soy, desde la posición 100 hasta la posición 100: {resultado}")

resultado = string.startswith("soy", -4, -1)
print(f"\n{string} comienza con la subcadena soy, desde la posición -4 a la posición -1: {resultado}")


print(f"\n {terminaPor.rjust(50,'=')}")

resultado = string.endswith("D")
print(f"\n{string} termina con la subcadena D: {resultado}")

resultado = string.endswith("d")
print(f"\n{string} termina con la subcadena d: {resultado}")

resultado = string.endswith("David")
print(f"\n{string} termina con la subcadena David: {resultado}")

resultado = string.endswith("David", 9)
print(f"\n{string} termina con la subcadena David, desde la posición 9: {resultado}")

resultado = string.endswith("David",9,14)
print(f"\n{string} termina con la subcadena David desde la posición 9 a la 14: {resultado}")

resultado = string.endswith("D",100,100)
print(f"\n{string} termina con la subcadena D desde la posición 100 a la 100: {resultado}")

resultado = string.endswith("D",-5,-4)
print(f"\n{string} termina con la subcadena D desde la posición -6 a la -5: {resultado}")

