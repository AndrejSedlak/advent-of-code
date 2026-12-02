from collections import Counter
from math import prod

def load(path): 
    with open(path, "r") as ex:
        return ex.read().split()

def part1(data):
    top3 = Counter(data).most_common(3)
    return prod(int(value) for value, _ in top3)

def part2(data):
    least3 = Counter(data).most_common()[-3:]
    return prod(int(value) for value, _ in least3)

if __name__ == "__main__":
    data = load("data.txt")
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")