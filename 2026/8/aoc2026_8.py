import math
import sys


# On each step N (starting with N=1), find the N letters that start
# from the Nth letter in the string, and copy those letters in the
# reverse order to the end of the string. So, step 1 would use just the
# first letter of the string, step 2 would use the 2 letters starting
# with the 2nd letter in the string, step 3 would use the 3 letters
# starting with the 3rd letter in the string, and so on.


def nth_term(seed, n):
    # closed form for 0 2 1 4 3 2 6 5 4 3 ...
    # could probably have done this more explicitly
    k = int(math.ceil((math.sqrt(8 * n + 1) - 1) / 2))
    j = int(n - k * (k - 1) / 2)
    a_n = 2 * k - j - 1
    if a_n < len(seed):
        return seed[a_n]
    return nth_term(seed, a_n - len(seed) + 1)


def generate(seed, start, length):
    for i in range(start - len(seed), start + length - len(seed)):
        print(nth_term(seed, i), end="")
    print()


seed_line = sys.stdin.readline()
assert seed_line.startswith("Seed: ")
seed = seed_line.strip().split()[1]

start_line = sys.stdin.readline()
assert start_line.startswith("Password start: ")
start = int(start_line.strip().split()[2])
# for part 2, run with 100000000000000
if len(sys.argv) > 1:
    start += int(sys.argv[1])

length_line = sys.stdin.readline()
assert length_line.startswith("Password length: ")
length = int(length_line.strip().split()[2])

print(f"{seed=}")
print(f"{start=}")
print(f"{length=}")

generate(seed, start, length)
