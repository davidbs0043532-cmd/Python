#Ejemplo de break
print("While con la sentencia de break \n")
contador = 0
print("Se parará en el número 5 \n")
while contador < 10 :
    contador += 1
    if contador == 5:
        print("Valor actual de contador: ", contador)
        break
    
    
print("Fin del programa, se ejecutó el break")
