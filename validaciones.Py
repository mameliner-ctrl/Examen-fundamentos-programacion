#===programa principal(MENU)=====
def leer_opcion():
  """Lee y valida la opción del menú. Retorna un entero entre 1 y 6"""
  while True:
    try:
      opcion = int(input("Ingrese opción: "))
      if 1 <= opcion <= 6:
        return opcion
      else:
        print("Debe seleccionar una opción válida")
    except ValueError:
      print("Debe seleccionar una opción válida")
def unidades_tipo(tipo, arreglos, bodega):
  """Opción 1: Suma las unidades por tipo de arreglo. No retorna nada"""
  tipo = tipo.lower()
  total = 0
  for codigo, datos in arreglos.items():
    if datos[1].lower() == tipo: # datos[1] es el tipo
      total += bodega[codigo][1] # bodega[codigo][1] son las unidades
  print(f"El total de unidades disponibles es: {total}")
def busqueda_precio(p_min, p_max, arreglos, bodega):
  """Opción 2: Busca arreglos por rango de precio con stock. No retorna nada"""
  encontrados = []
  for codigo, datos_bodega in bodega.items():
    precio = datos_bodega[0]
    unidades = datos_bodega[1]
    if p_min <= precio <= p_max and unidades!= 0:
      nombre = arreglos[codigo][0]
      encontrados.append(f"{nombre}--{codigo}")
  if encontrados:
    encontrados.sort()
    print(f"Los arreglos encontrados son: {encontrados}")
  else:
    print("No hay arreglos en ese rango de precios.")
def buscar_codigo(codigo, bodega):
  """Retorna True si el código existe en bodega, False si no. No distingue mayúsculas"""
  codigo = codigo.upper()
  return codigo in bodega
def actualizar_precio(codigo, nuevo_precio, bodega):
  """Opción 3: Actualiza precio si el código existe. Retorna True/False"""
  codigo = codigo.upper()
  if buscar_codigo(codigo, bodega):
    bodega[codigo][0] = nuevo_precio # precio es la posición 0
    return True
  return False
# Validaciones para Opción 4
def validar_no_vacio(dato):
  return dato.strip()!= ""
def validar_tamano(tamano):
  return tamano.upper() in ['S', 'M', 'L']
def validar_incluye_tarjeta(resp):
  resp = resp.lower()
  return resp in ['s', 'n']
def validar_precio(precio):
  return isinstance(precio, int) and precio > 0
def validar_unidades(unidades):
  return isinstance(unidades, int) and unidades >= 0
def agregar_arreglo(codigo, nombre, tipo, color, tamano, incluye_tarjeta, temporada, precio, unidades, arreglos, bodega):
  """Agrega el arreglo en ambos diccionarios. Retorna True si se agregó, False si ya existía"""
  codigo = codigo.upper()
  if codigo in arreglos:
    return False
  incluye = True if incluye_tarjeta.lower() == 's' else False
  arreglos[codigo] = [nombre, tipo.lower(), color.lower(), tamano.upper(), incluye, temporada.lower()]
  bodega[codigo] = [precio, unidades]
  return True
def eliminar_arreglo(codigo, arreglos, bodega):
  """Opción 5: Elimina el arreglo de ambos diccionarios. Retorna True/False"""
  codigo = codigo.upper()
  if buscar_codigo(codigo, bodega):
    del arreglos[codigo]
    del bodega[codigo]
    return True
  return False
def main():
  # Diccionarios iniciales - creados en el programa principal
  arreglos = {
    'FLO1': ['Ramo Primavera', 'ramo', 'rosado', 'M', True, 'primavera'],
    'FLO2': ['Caja Elegante', 'caja', 'blanco', 'L', True, 'todo año'],
    'FLO3': ['Ramo Solar', 'ramo', 'amarillo', 'S', False, 'verano'],
    'FLO4': ['Centro Mesa', 'centro', 'rojo', 'M', True, 'todo año'],
    'FLO5': ['Ramo Bosque', 'ramo', 'verde', 'L', False, 'otoño'],
    'FLO6': ['Caja Noche', 'caja', 'morado', 'M', True, 'invierno']
  }
  bodega = {
    'FLO1': [15990, 8],
    'FLO2': [29990, 3],
    'FLO3': [9990, 12],
    'FLO4': [24990, 5],
    'FLO5': [19990, 0],
    'FLO6': [22990, 6]
  }