from collections import Counter
import sys

def dist(loc, cursor):
    if loc > cursor:
        return loc - cursor
    else:
        return (6 - cursor) + loc

waypoints = "roygbv"
locs = {c: i for i, c in enumerate(waypoints)}

program = sys.stdin.readline().strip()
instr = Counter(program)
cursor = 0
distance = 0
new_program = ""
while len(instr) > 0:
    # find the instruction that would cause the most travel
    max_d = 0
    max_instr = None
    for p in instr:
        loc = locs[p]
        d = dist(loc, cursor)
        if d > max_d:
            max_d = d
            max_instr = p
    # update the stats and the rearranged program
    new_program += max_instr
    loc = locs[max_instr]
    distance += max_d
    cursor = loc
    # remove that instruction from the pool
    instr[max_instr] -= 1
    if instr[max_instr] == 0:
        del instr[max_instr]

print(new_program)
print(distance)
