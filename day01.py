from aocd import get_data
from collections import Counter

EXEMPLE = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

def parse(texte: str) -> list:
    return texte.strip().splitlines()

def part1(data: list) -> int:
    count = Counter(int(x) for x in data)
    sorted_count = sorted(count.items(), key=lambda kv: kv[1], reverse=True)
    most_common = [pair[0] for pair in sorted_count[:3]]
    print (most_common)
    return (most_common[0]*most_common[1]*most_common[2])

def part2(data) -> int:
    return 0

if __name__ == "__main__":
    data = parse(EXEMPLE)
    assert part1(data) == 186276

    data = parse(get_data(day=1, year=2026))
    print("Partie 1 :", part1(data))
    print("Partie 2 :", part2(data))