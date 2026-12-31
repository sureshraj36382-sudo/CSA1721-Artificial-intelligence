colors = ['Red', 'Green', 'Blue']

neighbors = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D'],
    'D': ['B', 'C']
}

result = {}

def csp(region):
    if region == len(neighbors):
        return True

    city = list(neighbors)[region]

    for color in colors:
        if all(result.get(n) != color for n in neighbors[city]):
            result[city] = color
            if csp(region + 1):
                return True
            del result[city]

    return False

if csp(0):
    print("Map Coloring:", result)
else:
    print("No solution")
