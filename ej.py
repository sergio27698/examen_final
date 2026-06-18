while True:
    usuario =input("Ingrese el usuario").lower()
    usuario=usuario.strip()
    if "fin" in usuario:
        print("Acceso concedido")
    else:
        print("No hay fin en la palabra")
        break




