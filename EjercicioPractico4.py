opcion = int(input("Esto es una calculadora, que quieres hacer: \n 1.- Sumar \n 2.- Restas \n 3.- Multiplicar \n 4.- Dividir \n 5.- Dividir con resto entero \n 6.- Exponente \n 7.- Resto de una división \n"))
num1 = int(input("Dime el primer número: "))
num2 = int(input("Dime el segundo número: "))
if opcion== 1:
    resultado = num1+num2
    print("El resultado es: ", resultado)
if opcion== 2:
    resultado = num1-num2
    print("El resultado es: ", resultado)
if opcion== 3:
    resultado = num1*num2
    print("El resultado es: ", resultado)
if opcion== 4:
    resultado = num1/num2
    print("El resultado es: ", resultado)
if opcion== 5:
    resultado = num1//num2
    print("El resultado es: ", resultado)
if opcion== 6:
    resultado = num1**num2
    print("El resultado es: ", resultado)
if opcion== 7:
    resultado = num1%num2
    print("El resultado es: ", resultado)
