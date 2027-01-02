
from collections import deque

def solve(start, goal):
    q = deque([(start, [])])
    visited = {tuple(start)}
    while q:
        state, path = q.popleft()
        if state == goal:
            return path + [state]
        i = state.index(0)
        for j in [i-3, i+3, i-1, i+1]:
            if 0 <= j < 9 and (abs(i-j) != 1 or i//3 == j//3):
                new = state[:]
                new[i], new[j] = new[j], new[i]
                if tuple(new) not in visited:
                    visited.add(tuple(new))
                    q.append((new, path + [state]))
    return None

start = [1,2,3,4,0,6,7,5,8]
goal = [1,2,3,4,5,6,7,8,0]
result = solve(start, goal)
for step in result or []:
    print(step[:3], "\n", step[3:6], "\n", step[6:], "\n")
