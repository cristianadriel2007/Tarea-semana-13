# Método que verifica si una persona es mayor de edad
def es_mayor_de_edad(nombre, edad):
    if edad >= 18:
        return True
    else:
        return False


# Programa principal
nombre = "Cristian"
edad = 34

resultado = es_mayor_de_edad(nombre, edad)

if resultado:
    print(nombre, "es mayor de edad")
else:
    print(nombre, "es menor de edad")