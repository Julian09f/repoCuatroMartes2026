from funciones import registrar_usuarios
from funciones import *

usuarios = registrar_usuarios(30)
medidas = registrar_medidas(200)
promedio= promediar_medidas(medidas)
clasificacion = clasificar_promedios(promedio)

print(f"El promedio de las medidas es: {promedio}")
print(f"La clasificacion es: {clasificacion}")
