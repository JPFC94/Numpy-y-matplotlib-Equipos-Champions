#visualizador equipos champions
import numpy as np
import matplotlib.pyplot as plt

textos = np.loadtxt(
    "equiposChampions.csv",
    delimiter=',',
    skiprows=1,
    usecols=(0,1),
    dtype=str
    )
numeros = np.loadtxt(
    "equiposChampions.csv",
    delimiter=',',
    skiprows=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=int
    )
equipos = textos[:, 0]
paises = textos[:, 1]

ganados = numeros[:, 0]
empatados = numeros[:, 1]
perdidos = numeros[:, 2]
goles_favor = numeros[:, 3]
goles_contra = numeros[:, 4]

puntaje = ganados * 3 + empatados

diferencia_goles = goles_favor - goles_contra

resultados = []
for i in range(len(equipos)):
    linea = equipos[i] + ',' + paises[i] + ',' + str(ganados[i]) + ',' + str(empatados[i]) + ',' + str(perdidos[i]) + ',' + str(goles_favor[i]) + ',' + str(goles_contra[i]) + ',' + str(puntaje[i]) + ',' + str(diferencia_goles[i]) + "\n"
    resultados.append(linea)

np.savetxt(
    "tabla_posiciones.csv",
    resultados,
    delimiter=',',
    header = "Equipo, Pais, Ganados, Empatados, Perdidos, Goles a favor, Goles en contra, Puntaje, Diferencia de goles",
    fmt = "%s" #esto indica que esta en string el %s
)
#grafica de barras :b
nombre_equipos = []
puntaje_equipos = []
for i in range(len(equipos)):
    nombre_equipos.append(equipos[i])
    puntaje_equipos.append(puntaje[i])
rgb_255 = (255, 0, 0)
rgba_norm = (rgb_255[0]/255, rgb_255[1]/255, rgb_255[2]/255, 0.5)
plt.bar(nombre_equipos, puntaje_equipos, color=rgba_norm)
plt.title("Puntaje de equipos en la Champions League")
plt.xlabel("Equipos")
plt.ylabel("Puntaje")
plt.xticks(rotation=45, ha="right")   #el xticks es para rotar los nombres de los equipos y que no se vean amontonados que se veia feo
plt.tight_layout() # funciona para que no se vean cortados los nombres de los equipos
plt.savefig("graficaChampions.png")
