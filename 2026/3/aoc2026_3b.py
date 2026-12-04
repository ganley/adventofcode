# this is pretty gross. i kept tripping over double-counting some squares,
# and after several attempts to be smart about that, i gave up and just
# explicitly deduplicated them

import sys

trees = []
for line in sys.stdin:
    trees.append(line.strip())
for t in trees[1:]:
    assert len(t) == len(trees[0])

height = len(trees)
width = len(trees[0])

squares = set()
for i in range(height):
    for j in range(width):
        # (i, j) is nw corner
        if trees[i][j] == '#':
            for ii in range(i + 1, height):
                for jj in range(width):
                    if (i != ii or j != jj) and trees[ii][jj] == '#':
                        # (ii,jj) is ne corner
                        dx = ii - i
                        dy = jj - j
                        sw = (i - dy, j + dx)
                        se = (ii - dy, jj + dx)
                        if sw[0] >= 0 and sw[0] < height \
                            and sw[1] >= 0 and sw[1] < width \
                            and trees[sw[0]][sw[1]] == '#' \
                            and se[0] >= 0 and se[0] < height \
                            and se[1] >= 0 and se[1] < width \
                            and trees[se[0]][se[1]] == '#':
                            squares.add(tuple(sorted([(i, j), (ii, jj), se, sw])))

print(len(squares))
