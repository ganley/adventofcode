import sys

trees = []
for line in sys.stdin:
    trees.append(line.strip())
for t in trees[1:]:
    assert len(t) == len(trees[0])

height = len(trees)
width = len(trees[0])

squares = 0
for i in range(height):
    for j in range(width):
        for s in range(1, max(height, width)):
            if i + s >= height or j + s >= width:
                break
            ii = i + s
            jj = j + s
            if trees[i][j] == '#' and trees[ii][j] == '#' \
                and trees[i][jj] == '#' and trees[ii][jj] == '#':
                squares += 1

print(squares)
