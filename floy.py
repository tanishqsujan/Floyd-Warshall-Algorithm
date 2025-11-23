V = 4

INF = 99999

def floydWarshall(graph):
    
    """ dist [][] will be the output matrix that will finally have the shortest distances
        between every pair of vertices """

    """ Initializing the solution matrix same as input graph matrix
        Or we can say that the initial values of shortest distances
        are based on shortest paths considering no intermediate
        vertex. """
        
    dist = list(map(lambda i: list(map(lambda j: j, i)), graph))
    for k in range(V):
        
        for i in range(V):
        
            #Pick all vertices as destination for the above picked source
            for j in range(V):
            
               #If vertex k is on the shortest path from i to j, then update the value of dist[i][j]
               dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
            
    printSolution(dist)
    
def printSolution(dist):
    print("Following matrix shows the shortest distances between every pair of vertices")
    for i in range(V):
        for j in range(V):
            if(dist[i][j] == INF):
                print("%7s" % ("INF"), end=" ")
            else:
                print("%7d\t" % (dist[i][j]), end=' ')
            if j == V-1:
                print()
                
                
if __name__ == "__main__":
    graph = [[0, 5, INF, 10],
             [INF, 0, 3, INF],
             [INF, INF, 0, 1],
             [INF, INF, INF, 0]
            ]
    
    # Print the solution
    floydWarshall(graph)