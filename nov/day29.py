def get_next_location(matrix):
    pos1 = pos2 = None
    for r, row in enumerate(matrix):
        for c, v in enumerate(row):
            if v == 1:
                pos1 = (r, c)
            elif v == 2:
                pos2 = (r, c)

    dr = pos2[0] - pos1[0]
    dc = pos2[1] - pos1[1]

    rows, cols = len(matrix), len(matrix[0])
    r, c = pos2

    if not 0 <= r + dr < rows:
        dr = -dr
    if not 0 <= c + dc < cols:
        dc = -dc

    return [r + dr, c + dc]
