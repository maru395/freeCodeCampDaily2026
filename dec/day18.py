def create_board(dimensions):
    rows, cols = dimensions
    return [
        ["X" if (r + c) % 2 == 0 else "O" for c in range(cols)]
        for r in range(rows)
    ]
