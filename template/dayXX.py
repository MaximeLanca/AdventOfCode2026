from aocd import get_data

EXEMPLE = """

"""

def parse(texte: str):
    return texte.strip().splitlines()

def part1(data) -> int:
    return 0

def part2(data) -> int:
    return 0

if __name__ == "__main__":
    ex = parse(EXEMPLE)
    assert part1(ex) == 0 

    data = parse(get_data(day=1, year=2026))
    print("Partie 1 :", part1(data))
    print("Partie 2 :", part2(data))