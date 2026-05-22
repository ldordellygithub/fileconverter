inventario_vehiculosM = {
    "vehiculo1": {"marca": "Toyota", "modelo": "Corolla", "año": 2020, "color": "Rojo"},
    "vehiculo2": {"marca": "Honda", "modelo": "Civic", "año": 2019, "color": "Azul"},
    "vehiculo3": {"marca": "Ford", "modelo": "Mustang", "año": 2021},
}


descarga_info_Sede = {
    "Medellin": inventario_vehiculosM,
}


def display_inventario_sede(sede):
    if sede in descarga_info_Sede:
        inventario = descarga_info_Sede[sede]
        print(f"Inventario de vehículos en la sede de {sede}:")
        for vehiculo, detalles in inventario.items():
            print(f"{vehiculo}:")
            for clave, valor in detalles.items():
                print(f"  {clave}: {valor}")
    else:
        print(f"No se encontró información para la sede de {sede}.")



