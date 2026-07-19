nombre = input("Ingresa tu nombre: ")
edad_input = input("Ingresa tu edad: ")

if edad_input.isdigit():
    edad = int(edad_input)
    print(f"Hola {nombre}, tienes {edad} años.")
else:
    print("Error: La edad debe ser un número válido.")