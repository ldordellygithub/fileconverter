##  aprender   como a  manejar  exceptions  en  python:


"""def indexador(objeto, indice):
    return f"el  elemento  en  el  indice  {indice}  es: {objeto[indice]}"


try:
    resultado = indexador("python", 10)
    print(resultado)
except (IndexError):
    print("error: haz  colocando un indices  fuera  del  rango  permitido:")

except (TypeError):
    print("error: haz  colocado un indice  de  tipo  no  permitido:")

finally:
    print("fin del  programa.!")
    """

## libreria  para  date  y  time
import datetime


fecha_sistema = datetime.datetime.now()

##  ahora  vamos  a crear  nuetsar  propia  clase  de  excepcion  personalizada:


class  fondos_insuficientes(Exception):
    def __init__(self, mensaje):
        self.mensaje = mensaje


##  ya  creamos  nuestr a clase  ahora realizamos  una implemnetacion


class  registro_trassacionDB():
    def __init__(self, monto):
        self.monto = monto


class  enviar_comprobante():
    def __init__(self, mensaje,fecha, hora):
        self.mensaje = mensaje
        self.fecha = fecha
        self.hora = hora

    ## creamos  una  acciones para  enviar  el comprobante  a  nuestro  correo electronico

    def enviar_comprobante(self):
        return f"comprobante enviado a tu correo electronico el dia {self.fecha} a las {self.hora}"

    def registrar_envio(self):
        return f"registro de envio del comprobante a tu correo electronico el dia {self.fecha} a las {self.hora}"

    def confirmacion_envio(self):
        return f"confirmacion de envio del comprobante a tu correo electronico el dia {self.fecha} a las {self.hora}"

    def  anular_envio(self):
        return f"anulacion de envio del comprobante a tu correo electronico el dia {self.fecha} a las {self.hora}"



def  retirarSaldo(saldo, monto):
    if  monto  >= saldo:
        raise fondos_insuficientes("error: fondos insuficientes para realizar la transaccion")
    else:
        return f"trasacion  exitosa, tu nuevo saldo es: {saldo - monto}"

try:
    nuevo_Saldo = retirarSaldo(1000, 500)
    print(nuevo_Saldo)
except fondos_insuficientes as e:
    print(e.mensaje)
else:
    registro = registro_trassacionDB(nuevo_Saldo)
    comporobante = enviar_comprobante("comprobante de retiro de saldo", fecha_sistema.date(), fecha_sistema.time())
    print(comporobante.enviar_comprobante())

finally:
    print(f" execute in system  date:\n |{fecha_sistema.date()} |time: {fecha_sistema.time()} |")
