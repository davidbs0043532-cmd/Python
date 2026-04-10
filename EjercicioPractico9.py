

string = input("Dime el texto que quieras: ")

letra = input("Dime la letra donde quieres que finalice la ejecución del programa: ")

for character in string:
    if character.lower() == letra.lower():
        break
    elif character.lower()=="a":
        continue
    elif character.lower()=="e":
        continue
    elif character.lower()=="i":
        continue
    elif character.lower()=="o":
        continue
    elif character.lower()=="u":
        continue
    print(character, end="")
