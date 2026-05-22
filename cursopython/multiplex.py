##   validacion de  entrada  de  datos  con  map()  y  split()


##values_product, values_price, values_discount =  map(int,input("introduzca  el  valor  del  a  pagar , el precio y el descuento: ").split())

##print("confirmacin de  entrada:  >>  ",  end=" ")
## print(values_product, values_price, values_discount)


##  soliciatr  elemneto de  list  y set  uno por  uno


list = list()
set = set()

lista = int(input("introduzca  el  tamaño  de  la  lista: "))
conjunto = int(input("introduzca  el  tamaño  del  conjunto: "))

print("ahora introduzca  los  elementos  de  la  lista: ")
for i in range(lista):
    elemento = int(input(f"introduzca  el  elemento  {i+1}  de  la  lista: "))
    list.append(elemento)

print("ahora introduzca  los  elementos  del  conjunto: ")
for i in range(conjunto):
    elemento = int(input(f"introduzca  el  elemento  {i+1}  del  conjunto: "))
    set.add(elemento)

print("confirmacin de  entrada:  >>  ",  end="\n")
print("lista: ", list)
print("conjunto: ", set)
