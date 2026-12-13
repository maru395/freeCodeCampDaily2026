def game_of_life(board):
    rows = len(board)
    if rows == 0:
        return []
    cols = len(board[0])

    def live_neighbors(r, c):
        count = 0
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    count += board[nr][nc]
        return count

    result = []
    for r in range(rows):
        new_row = []
        for c in range(cols):
            n = live_neighbors(r, c)
            if board[r][c] == 1:
                new_row.append(1 if n in (2, 3) else 0)
            else:
                new_row.append(1 if n == 3 else 0)
        result.append(new_row)
    return result
