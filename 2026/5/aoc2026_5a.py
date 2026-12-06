import sys

def press(d, s):
    return str(int(d + s))

def mul(d, a):
    return str(int(d) * int(a))

def div(d, a):
    return str(int(d) // int(a))

def repl(d, a, b):
    return d.replace(a, b)

def octal(d):
    return format(int(d), "o")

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
    values = set()
    indices = [0] * 3
    while True:
        d = "0"
        for ix in indices:
            button = buttons[ix]
            d = button[0](d, *button[1:])
        values.add(int(d))
        if not increment(indices, len(buttons) - 1):
            return sum([int(v) for v in values])

buttons = parse(sys.stdin.readline().strip())
print(walk(buttons))

