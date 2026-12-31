import heapq

def astar(graph, h, start, goal):
    q = [(h[start], 0, start, [start])]
    visited = set()

    while q:
        f, cost, node, path = heapq.heappop(q)

        if node == goal:
            return path, cost

        if node not in visited:
            visited.add(node)

            for next, weight in graph[node]:
                if next not in visited:
                    new_cost = cost + weight
                    heapq.heappush(q, (new_cost + h[next],
                                      new_cost, next, path + [next]))

graph = {'A':[('B',1),('C',3)], 'B':[('D',3)],
         'C':[('D',1)], 'D':[]}

h = {'A':4, 'B':3, 'C':1, 'D':0}

path, cost = astar(graph, h, 'A', 'D')
print("Path:", path)
print("Cost:", cost)
