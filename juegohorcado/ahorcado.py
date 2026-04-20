# Programa para jugar el juego del ahorcado
import random

# Función modificada para leer el archivo seleccionado
def get_word(categoria): #busca el archivo txt a la opcion que eligio el usuario 
    try:
        # Abrimos el archivo correspondiente a la elección del usuario
        with open(f'./{categoria}.txt', 'r', encoding='utf-8') as f:
            # Leemos y separamos por comas o saltos de línea
            contenido = f.read()
            if "," in contenido:
                words = [w.strip() for w in contenido.split(",")]
            else:
                words = contenido.splitlines()
        
        index = random.randint(0, len(words) - 1)
        return words[index].lower()
    except FileNotFoundError:
        print(f"Error: El archivo {categoria}.txt no existe.")
        return None

# Función que dibuja el ahorcado
def draw(errors):
    ahorcado = ""
    match(errors):
        case 0:
            ahorcado = """
            _______
            |     |
            |
            |
            |
            |
            """
        case 1:
            ahorcado = """
            _______
            |     |
            |     O
            |
            |
            |
            """
        case 2:
            ahorcado = """
            _______
            |     |
            |     O
            |     |
            |
            |
            """
        case 3:
            ahorcado = """
            _______
            |     |
            |     O
            |    /|
            |
            |
            """
        case 4:
            ahorcado = """
            _______
            |     |
            |     O
            |    /|\\
            |
            |
            """
        case 5:
            ahorcado = """
            _______
            |     |
            |     O
            |    /|\\
            |    /
            |
            """
        case 6:
            ahorcado = """
            _______
            |     |
            |     O
            |    /|\\
            |    / \\
            |
            """
        case _:
            ahorcado = ""
    print(ahorcado)

# Escriba palabra con guiones y letras
def write_word(word, chars=""):
    new_word = ""
    for i in range(len(word)):
        if word[i] in chars:
            new_word += word[i] + " "
        else:
            new_word += "- "
    return new_word.strip()

# Definir función juego
def game():
    print('¡BIENVENIDO AL JUEGO DEL AHORCADO!')
    print('Selecciona una categoría para jugar:')
    print('1. Animales')
    print('2. Comida')
    print('3. Colores')
    print('4. Cosmeticos')
    print('5. Papeleria')
    
    opcion = input("Elige un número (1-5): ")
    
    # Diccionario para escoger la opción al nombre del archivo
    menu = {
        "1": "animales", 
        "2": "comida", 
        "3": "colores", 
        "4": "cosmeticos", 
        "5": "papeleria"
    }
    categoria_elegida = menu.get(opcion)

    if not categoria_elegida:
        print("Opción no válida.")
        return

    # Elige palabra según la categoría
    word = get_word(categoria_elegida)
    
    if not word:
        return

    print(f'\nCategoría seleccionada: {categoria_elegida.upper()}')
    print('¡Encuentra la palabra!')
    print('La palabra oculta es:')
    print(write_word(word))

    errors = 0
    chars = ""

    while True:
        char = input("\nEscribe una letra (o la palabra completa): ").lower()

        if (len(char) == 1 and char in word) or char == word:
            chars += char
            dashed_word = write_word(word, chars)
            print(dashed_word)

            if dashed_word.replace(" ", "") == word:
                print("¡GANASTE!")
                break
        else:
          
            draw(errors)
            errors += 1
            if errors == 7: 
                print(f"PERDISTE. La palabra era: {word}")
                break

# Inicio del programa
if __name__ == '__main__':
    game()