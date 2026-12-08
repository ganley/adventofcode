import sys


coords = {}
offsets = {}
betweens = {}


def calculate(name):
    if name in coords:
        return coords[name]

    if name in offsets:
        ref, dx, dy = offsets[name]
        ref_coords = calculate(ref)
        coords[name] = (ref_coords[0] + dx, ref_coords[1] + dy)
        return coords[name]

    if name in betweens:
        ref1, ref2 = betweens[name]
        ref1_coords = calculate(ref1)
        ref2_coords = calculate(ref2)
        coords[name] = ((ref1_coords[0] + ref2_coords[0]) // 2,
                        (ref1_coords[1] + ref2_coords[1]) // 2)
        return coords[name]

    assert False, f"{name} not found"


def read():
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if " at " in line:
            t = line.split()
            name = t[0]
            x, y = t[3].split(",")
            coords[name] = (int(x), int(y))
        elif " from " in line:
            t = line.split()
            name = t[0]
            ref = t[4]
            dx, dy = t[2].split(",")
            offsets[name] = (ref, int(dx), int(dy))
        elif " between " in line:
            t = line.split()
            name = t[0]
            ref1 = t[3]
            ref2 = t[5]
            betweens[name] = (ref1, ref2)
        else:
            assert False, f"unrecognized instruction: {line}"

read()
print(calculate("SHOVEL"))
