while True:
    comentario=input("Ingrese un comentario: ")
    if "malo" in comentario.lower():
        print("Tu comentario no cumple con las normas, intenta de nuevo.")
    else:
        print("Comentario publicado con éxito.")
        break    

