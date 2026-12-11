import sys


def print_region(region):
    for row in region:
        print(row)


def search(region, coords):
    print_region(region)
    print(f"{coords=}")

    height = len(region)
    width = len(region[0])

    q = [coords]
    dist = {coords: 0}
    while q:
        c = q[0]
        i, j = c
        q = q[1:]
        print(f"{c=} {q=}")
        for nc in [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]:
            if region[nc[0]][nc[1]] != '#' and nc not in dist:
                print(f"{nc}")
                dist[nc] = dist[c] + 1
                if region[nc[0]][nc[1]] == 'S':
                    return dist[c] + 1
                q.append(nc)

    return None


def find_robots(region):
    coords = []
    for i, row in enumerate(region):
        for j, c in enumerate(row):
            if c == '@':
                coords.append( (i, j) )
    return coords


def pad_region(region):
    width = len(region[0])
    pad_row = ['#'] * (width + 2)
    padded = [pad_row]
    for row in region:
        padded.append('#' + row + '#')
    padded.append(pad_row)
    print_region(padded)
    return padded


def do_region(region):
    region = pad_region(region)
    robot_coords = find_robots(region)
    dist = 0
    for c in robot_coords:
        dist += search(region, c)
    return dist


n = 0
region = []
answer = 1
for raw_line in sys.stdin:
    line = raw_line.strip()
    if not line:
        n += 1
        dist = do_region(region)
        print(f"region {n}: {dist=}")
        answer *= dist
        region = []
    else:
        region.append(line)

if region:
    n += 1
    dist = do_region(region)
    print(f"region {n}: {dist=}")
    answer *= dist

print(f"{answer=}")
