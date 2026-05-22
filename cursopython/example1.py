## vamos  a  leear   los  datos  del  usuario

entrada = input("Ingrese el nombre del archivo:\n").strip()

if not entrada:
    print("Error: Debe ingresar un nombre de archivo")
    exit(1)

try:
    ruta = f'/home/ldordelly/Descargas/{entrada}'
    ## agregamos  un  buffer  para  leer  el  archivo  linea  por linea
    buffer = []

    with open(ruta, 'r', encoding='utf-8') as origen ,\
         open('resultado.txt', 'w', encoding='utf-8') as destino:

        for linea in origen:
            buffer.append(linea.strip().upper() + '\n')
            if  len(buffer) >= 10:  # Escribir cada 10 líneas
                destino.writelines(buffer)
                buffer.clear()
        if buffer:  # Escribir cualquier línea restante
            destino.writelines(buffer)

except FileNotFoundError:
    print(f'No se encontró el archivo: {entrada}')
except Exception as e:
    print(f'Error al abrir el archivo: {e}')
finally:
    print('Proceso finalizado')
