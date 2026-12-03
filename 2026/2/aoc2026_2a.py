import sys

waypoints = "roygbv"
locs = {c: i for i, c in enumerate(waypoints)}

program = sys.stdin.readline().strip()
cursor = locs[program[0]]
distance = cursor
print(f"init: {cursor=} {distance=}")
for p in program[1:]:
    loc = locs[p]
    print(f"{p=} {loc=}")
    if loc > cursor:
        distance += loc - cursor
    else:
        distance += (6 - cursor) + loc
    cursor = loc
    print(f"now {cursor=} {distance=}")

print(distance)
