from collections import deque


def minDeliveryTime(grid: list[list[str]]) -> int:
    rows = len(grid)
    cols = len(grid[0])
    total_package = 0
    found = 0
    answer = 0
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    def bfs():
            nonlocal total_package
            nonlocal found
            nonlocal answer
            visited = set()
            queue = deque()

            for i in range(rows):
                for j in range(cols):
                    if grid[i][j] == "R":
                        queue.append((i, j, 0))
                        visited.add((i,j))
                    if grid[i][j] == "P":
                        total_package += 1
            while len(queue) >0 and total_package> 0:
                dr, dc, distance = queue.popleft()
                # print(f"bfs-> dr:{dr} dc: {dc} distance: {distance} grid[dr][dc]: {grid[dr][dc]}")
                if grid[dr][dc] == "P":
                    found += 1
                    answer = max(answer, distance)
                    # print("found")
                for r, c in directions:
                    cr = dr + r
                    cc = dc + c
                    if cr < rows and cr >= 0 and cc < cols and cc >= 0 and grid[cr][cc] != "#"  and (cr, cc) not in visited:
                        queue.append((cr, cc, distance+1))
                        visited.add((cr, cc))
            return answer
    bfs()
    if found >= total_package:
        return answer
    elif total_package ==0:
        return 0
    else:
        return -1


# source (0,0),(3,3) -> detination(1,3),(3,1)
example1 = [["R", ".", ".", "#"], [".", "#", ".", "P"],
            [".", ".", ".", "."], ["P", "#", ".", "R"]]
# 3
example2 = [["R", "#"], ["#", "P"],]
# -1
example3 = ["R", ".", "."]
# 0
example4 = ["R", "P"]
# 1
example5 = ["P", ".", "P"]
# -1
example6 = ["R", "P", ".", "P"]
# 3

result_example1 = minDeliveryTime(example1)
print(f"Example 1 : {result_example1} expected: {3}")
result_example2 = minDeliveryTime(example2)
print(f"Example 2 : {result_example2} expected: {-1}")
result_example3 = minDeliveryTime(example3)
print(f"Example 3 : {result_example3} expected: {0}")
result_example4 = minDeliveryTime(example4)
print(f"Example 4 : {result_example4} expected: {1}")
result_example4 = minDeliveryTime(example4)
print(f"Example 4 : {result_example4} expected: {1}")
result_example5 = minDeliveryTime(example5)
print(f"Example 5 : {result_example5} expected: {-1}")
result_example6 = minDeliveryTime(example6)
print(f"Example 5 : {result_example6} expected: {3}")
# (.venv) tusharbudhe@Tushars-MBP tushar-kick-start-python % python DSA/bfs.py
# Example 1 : 3 expected: 3
# Example 2 : -1 expected: -1
# Example 3 : 0 expected: 0
# Example 4 : 1 expected: 1
# Example 4 : 1 expected: 1
# Example 5 : -1 expected: -1
# Example 5 : 3 expected: 3