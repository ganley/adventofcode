import sys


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


def sssp_corners(graph):
    corner_dists = {}
    for u, vs in graph.items():
        if len(vs) == 2:
            corner_dists[u] = sssp(graph, u)
    return corner_dists


g = read_grid()
corner_dists = sssp_corners(g)
assert len(corner_dists) == 4
corners = list(corner_dists.keys())
for u in g:
    if corner_dists[corners[0]][u] == corner_dists[corners[1]][u] \
        and corner_dists[corners[1]][u] == corner_dists[corners[2]][u] \
        and corner_dists[corners[2]][u] == corner_dists[corners[3]][u]:
        print(u)


