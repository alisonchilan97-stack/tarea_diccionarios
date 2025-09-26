
# Tarea: Trabajando con Diccionarios
# Archivo: tarea_diccionarios
# Autor: (Alison)
# 1) Crear un diccionario llamado informacion_personal con claves
#    "nombre", "edad" y "ciudad" (vamos a añadir "profesion" más adelante
#    para demostrar la operación de agregar una clave).
informacion_personal = {
    "nombre": "Lucho Alfonso",
    "edad": 30,
    "ciudad": "Manta"
}
# 2) Acceder al valor asociado con la clave "ciudad" y modificarlo.
print("Ciudad original:", informacion_personal["ciudad"])
informacion_personal["ciudad"] = "Manta"  # cambiamos la ciudad
print("Ciudad modificada:", informacion_personal["ciudad"])

# 3) Agregar una nueva clave-valor para "profesion".
informacion_personal["profesion"] = "Chef"

# 4) Verificar si la clave "telefono" existe; si no existe, agregarla.
if "telefono" not in informacion_personal:
    informacion_personal["telefono"] = "+593991234567"  # número ficticio

# 5) Eliminar la clave "edad" (según la instrucción).
if "edad" in informacion_personal:
    del informacion_personal["edad"]

# 6) Imprimir el diccionario final después de todas las operaciones.
print("\nDiccionario final:")
for clave, valor in informacion_personal.items():
    print(f"{clave}: {valor}")
