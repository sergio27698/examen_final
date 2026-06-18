while True:
    contraseña = input("Ingresa una contraseña: ")
    contraseña=contraseña.strip()
    if "12345" in contraseña:
        print("Contraseña insegura, ingresa otra: ")
    else:
        print("Acceso concedido")
        break