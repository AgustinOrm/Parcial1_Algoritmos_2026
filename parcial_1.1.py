from list_ import List

superheroes = [
    {
        "name": "Kang",
        "alias": "Kang the Conqueror",
        "real_name": "Nathaniel Richards",
        "short_bio": "Kang the Conqueror is a time-traveling warlord who has battled many heroes, especially the Avengers. He is known for his mastery of advanced technology and his ability to manipulate time.",
        "first_appearance": 1964,
        "is_villain": True
    },
    {
        "name": "Hulk",
        "alias": "The Hulk",
        "real_name": "Bruce Banner",
        "short_bio": "Hulk is a gamma-powered superhero with incredible strength and durability. He transforms into a green giant when angered or stressed.",
        "first_appearance": 1962,
        "is_villain": False
    },
    {
        "name": "Black Widow",
        "alias": "Natasha Romanoff",
        "real_name": "Natasha Romanoff",
        "short_bio": "Black Widow is a highly trained spy and former assassin with exceptional skills in hand-to-hand combat and espionage.",
        "first_appearance": 1964,
        "is_villain": False
    },
    {
        "name": "Black Cat",
        "alias": "Felicia Hardy",
        "real_name": "Felicia Hardy",
        "short_bio": "Black Cat is a skilled burglar with a unique power that brings bad luck to her enemies. She often operates in the gray area between hero and villain.",
        "first_appearance": 1979,
        "is_villain": True
    },
    {
        "name": "Iron Man",
        "alias": "Iron Man",
        "real_name": "Tony Stark",
        "short_bio": "A billionaire inventor who built a powered suit of armor to save his life and became a founding Avenger.",
        "first_appearance": 1963,
        "is_villain": False
    },
    {
        "name": "Magneto",
        "alias": "Master of Magnetism",
        "real_name": "Max Eisenhardt",
        "short_bio": "A powerful mutant with control over magnetic fields, often portrayed as an adversary to the X-Men, though with complex motivations.",
        "first_appearance": 1963,
        "is_villain": True
    },
    {
        "name": "Storm",
        "alias": "Storm",
        "real_name": "Ororo Munroe",
        "short_bio": "A mutant with the ability to manipulate weather, known for her leadership in the X-Men and her strong moral compass.",
        "first_appearance": 1975,
        "is_villain": False
    },
    {
        "name": "Venom",
        "alias": "Venom",
        "real_name": "Eddie Brock",
        "short_bio": "A journalist who bonds with an alien symbiote to become the anti-hero Venom, often torn between vengeance and justice.",
        "first_appearance": 1988,
        "is_villain": True
    },
    {
        "name": "Scarlet Witch",
        "alias": "Scarlet Witch",
        "real_name": "Wanda Maximoff",
        "short_bio": "A mutant with chaos magic and reality-warping powers, known for her complex role as both hero and threat.",
        "first_appearance": 1964,
        "is_villain": False
    },
    {
        "name": "Abomination",
        "alias": "Abomination",
        "real_name": "Emil Blonsky",
        "short_bio": "A former KGB agent who transforms into a gamma-powered monster and becomes one of Hulk's main enemies.",
        "first_appearance": 1967,
        "is_villain": True
    },
    {
        "name": "Adam Warlock",
        "alias": "Adam Warlock",
        "real_name": "Adam Warlock",
        "short_bio": "An artificially created perfect human who becomes a cosmic protector and wielder of the Soul Gem.",
        "first_appearance": 1967,
        "is_villain": False
    },
    {
        "name": "Angel",
        "alias": "Angel",
        "real_name": "Warren Worthington III",
        "short_bio": "A founding member of the X-Men with large feathered wings that allow him to fly.",
        "first_appearance": 1963,
        "is_villain": False
    },
    {
        "name": "Annihilus",
        "alias": "Annihilus",
        "real_name": "Annihilus",
        "short_bio": "A powerful insectoid ruler from the Negative Zone, obsessed with extending his lifespan.",
        "first_appearance": 1968,
        "is_villain": True
    },
    {
        "name": "Ant Man",
        "alias": "Ant Man",
        "real_name": "Hank Pym",
        "short_bio": "A brilliant scientist who discovered Pym Particles and became a size-changing superhero.",
        "first_appearance": 1962,
        "is_villain": False
    },
    {
    "name": "Captain America",
    "alias": "Captain America",
    "real_name": "Steve Rogers",
    "short_bio": "A super-soldier from World War II, Captain America is a symbol of heroism, justice, and patriotism in the Marvel Universe.",
    "first_appearance": 1941,
    "is_villain": False
    }
]

marvel = List(superheroes)

# Actividades de Recursividad:
# Punto 1: Función recursiva para buscar a Capitan America
def buscar_heroe_recursivo(lista, nombre_buscado, indice=0):
    # Busca un superhéroe por su nombre o alias de manera recursiva. Retorna True si lo encuentra o False en caso de que no.
    # Caso base 1: Llegamos al final de la lista y no lo encontramos
    if indice == len(lista):
        return False
    
    # Caso base 2: El héroe en el índice actual coincide con la búsqueda
    heroe_actual = lista[indice]
    if heroe_actual.get("name") == nombre_buscado or heroe_actual.get("alias") == nombre_buscado:
        return True

    # Avanzamos al siguiente índice
    return buscar_heroe_recursivo(lista, nombre_buscado, indice + 1)


# Punto 2: Función recursiva para listar los superhéroes
def listar_heroes_recursivo(lista, indice=0):
    # Recorre la lista e imprime el nombre y alias de cada superhéroe utilizando recursividad.
    # Caso base: Si el índice alcanza el tamaño de la lista, detenemos la ejecución
    if indice == len(lista):
        return
    
    # Imprimimos la información del superhéroe en el índice actual
    heroe = lista[indice]
    print(f"{indice + 1}. {heroe['name']} (Alias: {heroe['alias']})")
    
    # Llamamos a la función sumando 1 al índice
    listar_heroes_recursivo(lista, indice + 1)


# Consola de pruebas de las funciones creadas:

print("BÚSQUEDA RECURSIVA: ")
# Buscamos al capitan america ("captain america")
esta_capitan = buscar_heroe_recursivo(marvel, "Captain America")

if esta_capitan:
    print("Resultado: Capitán América SÍ se encuentra en la lista.")
else:
    print("Resultado: Capitán América NO se encuentra en la lista.")


print("LISTADO DE SUPERHÉROES: ")
listar_heroes_recursivo(marvel)