def pedir_numero(mensaje):
    while True:
        #manejo de errores 
        try:
            numero = float(input(mensaje))
            return numero
        except ValueError:
            print("escribe solo numeros")
numero_users = pedir_numero("ingrese un numero :")
print(numero_users)
