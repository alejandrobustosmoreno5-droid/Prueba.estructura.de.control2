caracter = input("Introduce un carácter (espacio para terminar): ").lower()

while caracter != " ":
    if caracter in "aeiou":
        print("VOCAL")
    else:
        print("NO VOCAL")

    caracter = input("Introduce otro carácter: ").lower()