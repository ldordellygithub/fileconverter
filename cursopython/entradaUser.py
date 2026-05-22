##  agregamos  archivo de  busqueda  de  usuario

archivo  = input('ingrese  el  nombre  del  archivo:\n')


try:
    contador = 0
    ##  colocamos  la  ruta  donde  se  encuentra  el  archivo  a  leer
    ruta = '/home/ldordelly/Descargas/' + archivo
    ##  abrimos  el  archivo  con  la  ruta  especificada
    manejador = open(ruta, 'r')
    for  linea  in manejador:
        if  linea.startswith('Subject:'):
            contador += 1
    print('hay', contador, 'lineas que comienzan con Subject')
    manejador.close()

except FileNotFoundError:
    print('no existe  o  no  se  puede  abrir', archivo)
    exit()
