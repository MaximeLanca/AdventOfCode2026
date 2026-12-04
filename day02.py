from aocd import get_data

EXEMPLE = """roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"""
def parse(texte: str):
    #return texte.strip().splitlines()
    return texte

PROGRAM = "roygbv"

def part1(data: str) -> int:
    pos = 0          # le robot démarre sur r (indice 0)
    total = 0
    for c in data:
        cible = PROGRAM.index(c) #Index donne la position de la lettre
        distance = (cible - pos - 1) % 6 + 1
        total += distance
        pos = cible
    return total


def part2(data) -> int:
    return 0

if __name__ == "__main__":
    ex = parse(EXEMPLE)
    assert part1(PROGRAM) == 11
    assert part1("obbvb") == 16
    assert part1("roygbv") == 11
    assert part1("vbgyor") == 30
    assert part1("vvvvvv") == 35

    data = parse(get_data(day=2, year=2026))
    print("Partie 1 :", part1(data))
    print("Partie 2 :", part2(data))