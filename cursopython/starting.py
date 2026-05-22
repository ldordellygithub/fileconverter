from inventario import display_inventario_sede as mostrar_inventario

input_User = input(
    "Ingrese la sede para mostrar el inventario de vehículos (ejemplo: Medellin): "
)

mostrar_inventario(input_User.title())

print("¡Gracias por usar el sistema de inventario de vehículos!")


print("Descarga  de  datos  completada... ¡Hasta luego!")
