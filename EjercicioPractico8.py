#Ejercicio para dar un número y que devuelva su tabla de multiplicar del 0 al 10

#Primera forma posible

numero =int(input("Dime el número del que quieres optener la tabla de multiplicar: \n"))
print("La tabla del " , numero, " es: ")
for indice in range(0,11):
    print(f"{numero} * {indice} = {numero * indice}")

#Segunda forma posible
    
numero =int(input("Dime el número del que quieres optener la tabla de multiplicar: \n"))
print("La tabla del " , numero, " es: ")
for indice in range(0,11):
    resultado = indice * numero
    print(numero, " * " , indice, " = " , resultado)
