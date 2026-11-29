#Advent of Code 2026 Day 00

from tools import files
import time

def test():

    data = [


    ]

    return data

def part1(data):

    print("Part 1: {}".format(data))


def part2(data):

    print("Part 2: {} ".format(data))

filename = "../input/00.txt"
data = files.input_as_string(filename)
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