from super_heroes_data import superheroes
from list_ import List
from tda_Cola import Cola, arribo, atencion, cola_vacia
from tda_Pila import Pila, apilar, desapilar, pila_vacia

marvel = List(superheroes)

# Definimos los criterios para la clase
def por_nombre(elemento):
    return elemento["name"]

def por_nombre_real(elemento):
    # una aclaración es que Sentinel no tiene nombre real, asi que aparece None
    return str(elemento["real_name"])

def por_aparicion(elemento):
    return elemento["first_appearance"]

# Añadimos los criterios a nuestra lista
marvel.add_criterion('name', por_nombre)
marvel.add_criterion('real_name', por_nombre_real)
marvel.add_criterion('appearance', por_aparicion)


# Punto 1: Listado ordenado por nombre (ascendente)

print("1) Personajes ordenados por nombre: ")
marvel.sort_by_criterion('name')
for heroe in marvel:
    print(heroe["name"])

# Punto 2: Determinar posición de La cosa (The Thing) y Rocket Raccoon
print("2) Posición de the thing y rocket racoon: ")

posicion_thing = marvel.search("The Thing", "name")
posicion_rocket = marvel.search("Rocket Raccoon", "name")

print(f"The Thing está en el índice: {posicion_thing}")
print(f"Rocket Raccoon está en el índice: {posicion_rocket}")

# Punto 3: Listar todos los villanos
print("3) Lista de villanos: ")
for heroe in marvel:
    if heroe["is_villain"]:
        print(heroe["name"])

# Punto 4: Villanos en cola y filtrado (< 1980)
print("4) Villanos que aparecieron antes de 1980: ")
cola_villanos = Cola()

for heroe in marvel:
    if heroe["is_villain"]:
        arribo(cola_villanos, heroe)

while not cola_vacia(cola_villanos):
    villano = atencion(cola_villanos)
    if villano["first_appearance"] < 1980:
        print(f"{villano['name']} - Año: {villano['first_appearance']}")

# Punto 5: Superhéroes que comienzan con Bl, G, My, y W
print("5) Superhéroes que comienzan con bl, g, m, w: ")
iniciales = ("bl", "g", "my", "w")
for heroe in marvel:
    # Filtramos que no sean villanos y coincidan con las iniciales de la consifna
    if not heroe["is_villain"] and heroe["name"].lower().startswith(iniciales):
        print(heroe["name"])

# Punto 6: Listado ordenado por nombre real
print("6) Personajes ordenados por nombre real: ")
marvel.sort_by_criterion('real_name')
for heroe in marvel:
    print(f"{heroe['real_name']} (Alias: {heroe['name']})")

# Punto 7: Listado de superhéroes por fecha de aparición
print("7) Superhéroes ordenados por fecha de aparición: ")
# Creamos una sub-lista solo de héroes para ordenarla
lista_heroes = List([h for h in marvel if not h["is_villain"]])
lista_heroes.add_criterion('appearance', por_aparicion)
lista_heroes.sort_by_criterion('appearance')

for heroe in lista_heroes:
    print(f"{heroe['name']} - Año: {heroe['first_appearance']}")


# Punto 8: Modificar nombre real del hombre ormiga (Ant Man) a Scott Lang
print("8) Modificando el nombre real de ant man: ")
indice_antman = marvel.search("Ant Man", "name")
if indice_antman is not None:
    marvel[indice_antman]["real_name"] = "Scott Lang"
    print(f"Modificación exitosa. El nuevo nombre real de Ant Man es: {marvel[indice_antman]['real_name']}")
else:
    print("No se encontró a Ant Man en la lista.")

# Punto 9: Biografía con "time-traveling" o "suit"
print("9) Personajes con 'time-traveling' o 'suit' en su biografía: ")
palabras_clave = ["time-traveling", "suit"]
for heroe in marvel:
    biografia = heroe["short_bio"].lower()
    # Si alguna de las palabras clave está en la biografía
    if any(palabra in biografia for palabra in palabras_clave):
        print(f"{heroe['name']} -> Bio: {heroe['short_bio'][:50]}...")

# Punto 10: Eliminar a Electro y Baron Zemo
print("10) Eliminar a electro y baron zemo: ")
# Instanciamos una pila para guardar temporlmente a los eliminados
pila_eliminados = Pila()

electro = marvel.delete_value("Electro", "name")
if electro:
    apilar(pila_eliminados, electro)

baron_zemo = marvel.delete_value("Baron Zemo", "name")
if baron_zemo:
    apilar(pila_eliminados, baron_zemo)

print("Información de los personajes eliminados (recuperados de la Pila):")
while not pila_vacia(pila_eliminados):
    personaje = desapilar(pila_eliminados)
    print(f"Nombre: {personaje['name']}")
    print(f"Nombre real: {personaje['real_name']}")
    print(f"Biografía: {personaje['short_bio']}")
    print(f"Primera aparición: {personaje['first_appearance']}")

print(f"Tamaño final de la lista Marvel: {marvel.size()} personajes.")