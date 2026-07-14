while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por tipo de arreglo")
    print("2. Búsqueda de arreglos por rango de precio")
    print("3. Actualizar precio de arreglo")
    print("4. Agregar arreglo")
    print("5. Eliminar arreglo")
    print("6. Salir")
    print("=====================================")
    opcion = leer_opcion()
    if opcion == 1:
      tipo = input("Ingrese tipo de arreglo a consultar: ")
      unidades_tipo(tipo, arreglos, bodega)
    elif opcion == 2:
      while True:
        try:
          p_min = int(input("Ingrese precio mínimo: "))
          p_max = int(input("Ingrese precio máximo: "))
          if p_min >= 0 and p_max >= 0 and p_min <= p_max:
            break
          else:
            print("Debe ingresar valores enteros")
        except ValueError:
          print("Debe ingresar valores enteros")
      busqueda_precio(p_min, p_max, arreglos, bodega)
    elif opcion == 3:
      while True:
        codigo = input("Ingrese código del arreglo: ")
        try:
          nuevo_precio = int(input("Ingrese nuevo precio: "))
          if nuevo_precio > 0:
            break
          else:
            print("El precio debe ser mayor que cero")
        except ValueError:
          print("El precio debe ser un número entero")
      if actualizar_precio(codigo, nuevo_precio, bodega):
        print("Precio actualizado")
      else:
        print("El código no existe")
      resp = input("¿Desea actualizar otro precio (s/n)?: ")
      while resp.lower()!= 'n':
        if resp.lower() == 's':
          break
        resp = input("¿Desea actualizar otro precio (s/n)?: ")
      if resp.lower() == 'n':
        continue
    elif opcion == 4:
      codigo = input("Ingrese código del arreglo: ")
      nombre = input("Ingrese nombre: ")
      tipo = input("Ingrese tipo: ")
      color = input("Ingrese color principal: ")
      tamano = input("Ingrese tamaño (S/M/L): ")
      incluye = input("¿Incluye tarjeta? (s/n): ")
      temporada = input("Ingrese temporada: ")
      try:
        precio = int(input("Ingrese precio: "))
        unidades = int(input("Ingrese unidades: "))
      except ValueError:
        print("Precio y unidades deben ser números enteros")
        continue
      # Validar todos los campos
      if not validar_no_vacio(codigo):
        print("El código no puede estar vacío")
      elif not validar_no_vacio(nombre):
        print("El nombre no puede estar vacío")
      elif not validar_no_vacio(tipo):
        print("El tipo no puede estar vacío")
      elif not validar_no_vacio(color):
        print("El color no puede estar vacío")
      elif not validar_tamano(tamano):
        print("El tamaño debe ser S, M o L")
      elif not validar_incluye_tarjeta(incluye):
        print("Debe ingresar s o n")
      elif not validar_no_vacio(temporada):
        print("La temporada no puede estar vacía")
      elif not validar_precio(precio):
        print("El precio debe ser un entero mayor que cero")
      elif not validar_unidades(unidades):
        print("Las unidades deben ser un entero mayor o igual a cero")
      else:
        if agregar_arreglo(codigo, nombre, tipo, color, tamano, incluye, temporada, precio, unidades, arreglos, bodega):
          print("Arreglo agregado")
        else:
          print("El código ya existe")
    elif opcion == 5:
      codigo = input("Ingrese código del arreglo a eliminar: ")
      if eliminar_arreglo(codigo, arreglos, bodega):
        print("Arreglo eliminado")
      else:
        print("El código no existe")
    elif opcion == 6:
      print("Programa finalizado.")
      break
main()