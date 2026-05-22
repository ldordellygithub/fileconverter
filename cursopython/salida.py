### crearmos  un arhivo  para  escribir  datos  en  un archivo  de texto

manejador = open("datos.txt", "w")
print(manejador)


##  escribimos  datos  en  el  archivo  de texto

manejador.write("hola  mundo  desde  el  archivo  de texto\n")
manejador.write("esta  es  una  segunda  linea  de  texto\n")
manejador.write("esta  es  una  tercera  linea  de  texto\n")



manejador.close()
print("datos  escritos  en  el  archivo  de texto  correctamente...")
