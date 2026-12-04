from aocd import get_data

EXEMPLE = """roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"""
def parse(texte: str):
    #return texte.strip().splitlines()
    return texte

COULEURS = "roygbv"

def part1(program: str) -> int:
    pos = 0          # le robot démarre sur r (indice 0)
    total = 0
    for c in program:
        cible = COULEURS.index(c)
        distance = (cible - pos - 1) % 6 + 1
        total += distance
        pos = cible
    return total


def part2(data) -> int:
    return 0

if __name__ == "__main__":
    ex = parse(EXEMPLE)
    assert part1(ex) == 11

    data = parse(get_data(day=1, year=2026))
    print("Partie 1 :", part1(data))
    print("Partie 2 :", part2(data))