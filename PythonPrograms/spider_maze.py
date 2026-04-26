def maze_helper(m, i, j):
    rows, cols = len(m), len(m[0])
    if i >= rows or j >= cols or m[i][j] == 'x':  # out-of-bounds && x check
        return 0
    elif i == rows-1 and j == cols-1:  # final position check
        return 1
    return maze_helper(m, i+1, j) + maze_helper(m, i, j+1)  # try right and down

def maze(m):
    return maze_helper(m, 0, 0)
