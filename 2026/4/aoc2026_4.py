import sys


# pad barcode with wildcards until its length is an even multiple of size
def pad(barcode, size):
    while len(barcode) % size != 0:
        barcode += '?'
    return barcode


# attempt to find a compression string of the given size
def compress(barcode, size):
    barcode = pad(barcode, size)
    pieces = []
    while barcode:
        pieces.append(barcode[:size])
        barcode = barcode[size:]
    for i in range(size):
        candidates = set(p[i] for p in pieces if p[i] != '?')
        if len(candidates) > 1:
            return None
    return size


# try increasing compression string lengths until one works
def analyze(barcode):
    for size in range(1, len(barcode) + 1):
        if compress(barcode, size):
            return size


assert len(sys.argv) >= 2, "First argument should be '1' or '2'"


if sys.argv[1] == "1":
    total = 0
    for line in sys.stdin:
        total += analyze(line.strip())
    print(total)
else:
    assert sys.argv[1] == "2"

    barcode = ""
    for line in sys.stdin:
        barcode += line.strip()
    print(analyze(barcode))


