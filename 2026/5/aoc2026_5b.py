import sys

def press(d, s):
    if len(d) == 4:
        return d
    return str(int(d + s))

def mul(d, a):
    prod = str(int(d) * int(a))
    if len(prod) > 4:
        return d
    return prod

def div(d, a):
    return str(int(d) // int(a))

def repl(d, a, b):
    v = d.replace(a, b)
    if len(v) > 4:
        return d
    return v

def octal(d):
    oct_val = format(int(d), "o")
    if len(oct_val) > 4:
        return d
    return oct_val

def bksp(d):
    if len(d) == 1:
        return "0"
    return d[:-1]

def parse(txt):
    buttons = []
    instrs = txt.split()
    for instr in instrs:
        assert instr[0] == '[' and instr[-1] == ']'
        instr = instr[1:-1]

        if instr[0] == '*':
            buttons.append( (mul, instr[1:]) )
        elif instr[0] == '/':
            buttons.append( (div, instr[1:]) )
        elif "->" in instr:
            a, b = instr.split("->")
            buttons.append( (repl, a, b) )
        elif instr == "oct":
            buttons.append( (octal,) )
        elif instr == "bksp":
            buttons.append( (bksp,) )
        else:
            buttons.append( (press, instr) )

    return buttons

def increment(indices, max_val):
    indices[0] += 1
    cursor = 0
    while indices[cursor] > max_val:
        indices[cursor] = 0
        cursor += 1
        if cursor >= len(indices):
            return None
        indices[cursor] += 1
    return indices

def walk(buttons):
    values = set(["0"])
    while True:
        new_values = set()
        for b in buttons:
            for v in values:
                new_v = b[0](v, *b[1:])
                if new_v != v and new_v not in values:
                    new_values.add(new_v)

        if len(new_values) == 0:
            return sum([int(v) for v in values])

        values.update(new_values)

buttons = parse(sys.stdin.readline().strip())
print(walk(buttons))
