import itertools
import numpy as np
from scipy.linalg import lstsq
import sys


index = {}
next_index = 0
def get_index(name):
    global index, next_index

    if name in index:
        return index[name]
    index[name] = next_index
    next_index += 1
    return index[name]


# choose and store indices for all symbols
def build_index(f):
    for raw_line in f:
        line = raw_line.strip()
        t = line.split()
        if " at " in line:
            get_index(t[0])
        elif " from " in line:
            t = line.split()
            get_index(t[0])
            get_index(t[4])
        elif " between " in line:
            t = line.split()
            get_index(t[0])
            get_index(t[3])
            get_index(t[5])
        else:
            assert False, f"unrecognized instruction: {line}"


# build the equations and the b vectors for x and y
def build_equations(f):
    equations = []
    x_vec = []
    y_vec = []

    for raw_line in f:
        line = raw_line.strip()
        equation = [0.0] * next_index

        if " at " in line:
            t = line.split()
            name = t[0]
            ix = get_index(name)
            x, y = t[3].split(",")
            equation[ix] = 1.0
            x_vec.append(float(x))
            y_vec.append(float(y))
        elif " from " in line:
            t = line.split()
            name = t[0]
            name_ix = get_index(name)
            ref = t[4]
            ref_ix = get_index(ref)
            dx, dy = t[2].split(",")
            # name - ref = (dx, dy)
            equation[name_ix] = 1.0
            equation[ref_ix] = -1.0
            x_vec.append(float(dx))
            y_vec.append(float(dy))
        elif " between " in line:
            t = line.split()
            name = t[0]
            name_ix = get_index(name)
            ref1 = t[3]
            ref1_ix = get_index(ref1)
            ref2 = t[5]
            ref2_ix = get_index(ref2)

            # name = (ref1 + ref2) / 2
            # 2 * name = ref1 + ref2
            # 2 * name - ref1 - ref2 = 0
            equation[name_ix] = 2.0
            equation[ref1_ix] = -1.0
            equation[ref2_ix] = -1.0
            x_vec.append(0.0)
            y_vec.append(0.0)
        else:
            assert False, f"unrecognized instruction: {line}"

        equations.append(equation)

    print(f"{len(equations[0])} x {len(equations)} = {len(y_vec)}")

    return equations, x_vec, y_vec


assert len(sys.argv) == 2, f"usage: {sys.argv[1]} <filename>"

with open(sys.argv[1]) as f:
    build_index(f)
    print(f"max index = {next_index}")

x_index = get_index("X")
with open(sys.argv[1]) as f:
    x_equations, x_vec, y_vec = build_equations(f)
    a = np.array(x_equations)
    bx = np.array(x_vec)
    print(f"{a.shape=}")
    print(f"{bx.shape=}")
    x, _, _, _ = lstsq(a, bx)
    print(f"x = {x[x_index]}")

    by = np.array(y_vec)
    print(f"{a.shape=}")
    print(f"{by.shape=}")
    y, _, _, _ = lstsq(a, by)
    print(f"y = {y[x_index]}")


