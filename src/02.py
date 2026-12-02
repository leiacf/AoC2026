#Advent of Code 2026 Day 02

from tools import files
import time

def test():

    #data = "obbvb"  #16
    #data = "roygbv" #11
    #data = "vbgyor" #30
    #data = "vvvvvv" #35

    #data = "rybryb"
    #data = "vrvbvg"
    #data = "groovyyoyo"
    data = "roygbvroygbvroygbv"

    return data

def calculate(data):

    robot = "r"
    distance = 0

    #roygbv

    for letter in data:
 
        check = robot+letter

        match check:
            case "rr" | "oo" | "yy" | "gg" | "bb" | "vv":
                distance += 6
            case "ro" | "oy" | "yg" | "gb" | "bv" | "vr":
                distance += 1
            case "ry" | "og" | "yb" | "gv" | "br" | "vo":
                distance += 2
            case "rg" | "ob" | "yv" | "gr" | "bo" | "vy":
                distance += 3
            case "rb" | "ov" | "yr" | "go" | "by" | "vg":
                distance += 4
            case "rv" | "or" | "yo" | "gy" | "bg" | "vb":
                distance += 5

        robot = letter

    return distance

def rearrange(data):

    rearranged = []
    order = "rvbgyo"

    for letter in order:

        while data.find(letter) != -1:
            rearranged.append(letter)
            data = data[:data.find(letter)] + "" + data[data.find(letter)+1:]

    return "".join(rearranged)


def part1(data):

    distance = calculate(data)

    print("Part 1: {}".format(distance))


def part2(data):

    rearranged = rearrange(data)
    distance = calculate(rearranged)

    print("Part 2: {} ".format(distance))

filename = "../input/02.txt"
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