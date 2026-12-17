def dish_fetch(num):
    platillos = {
        1: "Gallo pinto",
        2: "Casado",
        3: "Olla de carne",
        4: "Arroz con pollo",
        5: "Chifrijo",
        6: "Tamales",
        7: "Picadillo de papa",
        8: "Chorreadas",
        9: "Patacones",
        10: "Sopa negra",
        11: "Arroz con camarones",
        12: "Empanadas",
        13: "Rice and beans",
        14: "Tortillas con queso",
        15: "Arroz con leche"
    }

    return {
        "id": num,
        "name": platillos.get(num, "Platillo no disponible")
    }


def main():
    print("MENÚ DE COMIDAS TÍPICAS DE COSTA RICA")
    print("-------------------------------------")

    for numero in range(1, 16):
        platillo = dish_fetch(numero)
        print(numero, "-", platillo["name"])

    num = int(input("Seleccione un platillo: "))
    platillo = dish_fetch(num)

    print("Platillo seleccionado:", platillo["name"])


if __name__ == "__main__":
    main()