

productos = ["Pan","Leche","cafe","tostado","cocaco la"]
precios   = [1500, 3700, 8500, 1000, 4500]
carrito   = []
cantidad  = []
total = 0
nombreTienda = "Mi tienda "
print(f'Bienvenidos a {nombreTienda}')

# for item in productos:
#     print(item)

# for posicion in range():
#      pass
# print(productos)



while True: 
    menu = f"""
MENU
    1. Productos
    2. Carrito ({len(carrito)} : ${total})
    3. Finalizar
"""
    print(menu)
    
    opcion = input("Seleccione una opcion: ")
    if opcion == "1":
        print(f"Productos disponibles: {len(productos)}")
        # cantP = int(input("Ingrese la cantidad de productos que desee ver: "))
        for posicion in range(5) :
            print('___________________')
            print(f'{posicion + 1 }. {productos[posicion]}  $  {precios[posicion]}')
            print('____________________')
        input("Continuar....")


    elif opcion == "2":
         print(f"Productos disponibles: {len(productos)}")
        # cantP = int(input("Ingrese la cantidad de productos que desee ver: "))
         for posicion in range(5) :
              print('___________________')
              print(f'{posicion + 1 }. {productos[posicion]}  $  {precios[posicion]}')
              print('____________________')
         busqueda = int(input("ingresa el numero del producto que desea: ")) - 1
         if busqueda < 0 or busqueda >= len(productos):
            print("Seleccione un rango especifico valido!" )
            input("Continuar")
            continue
         cantidad_busqueda = int(input(f"ingrese la cantidad del producto: {productos[busqueda]} $ {precios[busqueda]}"))
         carrito.append(productos[busqueda])
         cantidad.append(cantidad_busqueda)
         total = total + (cantidad_busqueda * precios[busqueda])
    elif opcion == "3":
        print("Gracias por tu compra hasta pronto")
        input("Continuar....")

        break
    else:
        print("Opcion no valida")

    





