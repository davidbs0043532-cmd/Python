#Ejercicio práctico substrings

frase = input("Dime la frase que quieras: ")
palabra = input("Dime la palabra que quieres borrar: ")

substring = ""

indice = frase.find(palabra)

substring = frase[0:indice] + frase[indice + len(palabra) + 1 :]

print(substring)
