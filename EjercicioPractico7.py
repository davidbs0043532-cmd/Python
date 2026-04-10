#Invertir una frase o palabra

frase = input("Dime la frase que quieres invertir: ")
numero = -1
fraseInvertida =""
for character in frase:
    substring = frase[numero]
    numero -= 1
    print(substring)
    fraseInvertida += substring
print(fraseInvertida)
