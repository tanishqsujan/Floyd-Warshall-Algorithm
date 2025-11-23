from collections import defaultdict

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(list)

    def addEdge(self, u, v):
        self.graph[u].append(v)

    def countPathsUtil(self, u, d, visited, count):
        visited[u] = True

        if u == d:
            count[0] += 1
        else:
            for i in self.graph[u]:
                if not visited[i]:
                    self.countPathsUtil(i, d, visited, count)

        visited[u] = False

    def countPaths(self, s, d):
        visited = [False] * self.V
        count = [0]
        self.countPathsUtil(s, d, visited, count)
        return count[0]


g = Graph(4)
g.addEdge(0, 1)
g.addEdge(0, 2)
g.addEdge(0, 3)
g.addEdge(2, 0)
g.addEdge(2, 1)
g.addEdge(1, 3)

s = 2  
d = 3  

print("Total paths from {} to {}: {}".format(s, d, g.countPaths(s, d)))
