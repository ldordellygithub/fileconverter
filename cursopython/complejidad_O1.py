## Nivel 1 — Fácil: operaciones atómicas

##  vamos  a  importar  una  libreria  para  calcular  el  tiempo  de  ejecucion y su  complejidad  O(1)
import time
from  functools import lru_cache


def  get_default_value():
    status_cliente = 'Ok'
    return f"Status: {status_cliente}"



##  devolver  par  o  impar con  O(1)


def   es_par_o_impar(numero):
    return "Par" if numero % 2 == 0 else "Impar"


## acceso  por Medio: acceso directo y estructuras adecuadas


def  firts_elemnt(list):
    return list[0]

###  dicccionario  por  mapa


roles ={
    1: "Admin",
    2: "User",
    3: "Guest",
    4: "Moderator"
}


def  get_role(user_id):
    return roles.get(user_id, "desconocido")


##   set  para verificar  existencia  de  elementos


users  =  {"Alice", "Bob", "Charlie", "David"}

def  is_active_user(username):
    return username in users

prioridades = {
    'admin': 1,
    'user': 2,
    'invitado': 3
}

def  prioridad_usuario(rol):
    return prioridades.get(rol, 0)




##  implemantacion de  cache / memorizacion


@lru_cache(maxsize=128)

def  get_config(key):
    time.sleep(0.1)  # Simula un retraso en la obtención de la configuración
    return f"Valor de configuración para {key}"

##  primera  llamada  a  la  función  para  llenar  la cache
print(get_config("database_url"))  # Esto tomará tiempo debido al retraso simulado

## segunda  llamada a  la  funcion

print(get_config("database_url"))  # Esto será mucho más rápido debido a la memorización

##  vizualizar  estadisticas  de  cache
print(f"Cache hits: {get_config.cache_info().hits}")
print(f"Cache misses: {get_config.cache_info().misses}")
print(f"Cache size: {get_config.cache_info().currsize}")
print(f"Cache max size: {get_config.cache_info().maxsize}")




""" scrip para  medir  complejida de la  funcion  y  algoritmmo
if __name__ == "__main__":
    num_ejecuciones = 10000

    # calentamos  el  sistema  para  obtener  resultados  mas  precisos
    for _ in range(100):
        get_default_value()


    ## medimos  con presicion el  tiempo  de  ejecucion  de  la  funcion  get_default_value()

    start_time = time.perf_counter()
    for _ in range(num_ejecuciones):
        get_default_value()
    end_time = time.perf_counter()

    tiempo__total = end_time - start_time
    print("numero de ejecuciones: ", num_ejecuciones)
    print(f"Tiempo total de ejecución para {num_ejecuciones} ejecuciones: {tiempo__total:.6f} segundos")
    print(f"Tiempo promedio por ejecución: {tiempo__total / num_ejecuciones:.10f} segundos")
    print("tiempi  en nanosegundos: ", tiempo__total * 1e9, " nanosegundos")

"""
