def solve_n_queens(n):
    """
    Return list of solutions. Each solution is a list of strings,
    where 'Q' marks a queen and '.' an empty cell.
    """
    solutions = []
    cols = set()
    pos_diags = set()  # r + c
    neg_diags = set()  # r - c
    board = [["."] * n for _ in range(n)]
    print(board)

    def backtrack(row):
        print(row)
        if row == n:
            solutions.append(["".join(r) for r in board])
            return
        for col in range(n):
            if col in cols or (row + col) in pos_diags or (row - col) in neg_diags:
                continue
            # place
            cols.add(col)
            pos_diags.add(row + col)
            neg_diags.add(row - col)
            board[row][col] = "Q"

            backtrack(row + 1)

            # remove
            cols.remove(col)
            pos_diags.remove(row + col)
            neg_diags.remove(row - col)
            board[row][col] = "."

    backtrack(0)
    print(solutions)
    return solutions

# Example:
for sol in solve_n_queens(4):
    for row in sol:
        print(row)
    print()
