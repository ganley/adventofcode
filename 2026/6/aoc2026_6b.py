import sys


# coordinates for the sample input
#COORDS = {
#    1: (11, 20),
#    2: (10, 22),
#    3: (12, 20)
#}
#TARGET_ID = 7

# coordinates for the real input
COORDS = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}
TARGET_ID = 2026


def read_grid():
    graph = {}
    for line in sys.stdin:
        t = line.strip().split("-")
        u = int(t[0])
        vs = [int(x) for x in t[1].split(",")]
        for v in vs:
            if u not in graph:
                graph[u] = set()
            graph[u].add(v)

            if v not in graph:
                graph[v] = set()
            graph[v].add(u)

    return graph


# single-source shortest paths via BFS
def sssp(graph, src):
    dists = {src: 0}
    done = 1
    while done < len(graph):
        for u in list(dists.keys()):
            for v in graph[u]:
                if v not in dists:
                    dists[v] = dists[u] + 1
                    done += 1

    return dists


g = read_grid()
# do SSSP from each of the fixed vertices
fvd = {}
for u in [1, 2, 3]:
    fvd[u] = sssp(g, u)

# rather than trying to do algebra in L1 geometry, just try all coords

# we're looking for the coord where the geometric distance to all three
# fixed vertices is proportional to the graph distance to them

max_coord = max([max(c[0], c[1]) for c in COORDS.values()])

for x in range(max_coord + 1):
    for y in range(max_coord + 1):
        gd = {}
        for u in [1, 2, 3]:
            gd[u] = abs(x - COORDS[u][0]) + abs(y - COORDS[u][1])
        if gd[1] / fvd[1][TARGET_ID] == gd[2] / fvd[2][TARGET_ID] \
            and gd[2] / fvd[2][TARGET_ID] == gd[3] / fvd[3][TARGET_ID]:
            print(f"({x},{y})")

