#Advent of Code 2026 Day 1

from tools import files
from collections import Counter
import time

def test():

    data = [

        "57",
        "57",
        "55",
        "57",
        "76",
        "78",
        "57",
        "45",
        "43",
        "78",
        "43",
        "76",
        "43",
        "78",
        "57",
        "45",
        "57",
        "76",
        "43",
        "43",
        "76"

    ]

    return data

def parse(data):

    numbers = [int(x) for x in data]

    return numbers 

def count_most(numbers):

    amounts = Counter(numbers)
    total = 1

    for value, _ in amounts.most_common(3):
        total *= value

    return total

def count_least(numbers):

    amounts = Counter(numbers)
    total = 1

    for value, _ in amounts.most_common()[:-4:-1]:
        total *= value

    return total

def part1(data):

    numbers = parse(data)
    multiplied = count_most(numbers)

    print("Part 1: {}".format(multiplied))


def part2(data):

    numbers = parse(data)
    multiplied = count_least(numbers)

    print("Part 2: {} ".format(multiplied))

filename = "../input/01.txt"
data = files.input_as_list(filename)
#data = test()

print()

start1 = time.perf_counter()
part1(data)
end1 = time.perf_counter()

start2 = time.perf_counter()
part2(data)
end2 = time.perf_counter()

print()
print("Spent {:>7.3f} seconds on Part 1".format(end1-start1))
print("Spent {:>7.3f} seconds on Part 2".format(end2-start2))