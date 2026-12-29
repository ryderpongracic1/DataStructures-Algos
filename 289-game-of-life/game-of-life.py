class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        ROWS, COLS = len(board), len(board[0])

        # Live: 2 or 3 live neighbors = survives, else dies
        # Dead: 3 live neighbors: becomes live

        # 8 neighbor directions
        dirs = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

        swap = set() # (r,c) which will swap values

        # First pass: count neighbors
        for r in range(ROWS):
            for c in range(COLS):
                count = 0
                for dr, dc in dirs:
                    # neigbor idx
                    nr, nc = dr + r, dc + c

                    # out of bounds
                    if not (0 <= nr < ROWS) or not (0 <= nc < COLS):
                        continue
                    
                    if board[nr][nc] == 1:
                        count += 1

                # live cell will die
                if board[r][c] == 1 and count != 2 and count != 3:
                    swap.add((r, c))

                elif board[r][c] == 0 and count == 3:
                    swap.add((r, c))

        # Second pass: apply update simulatenously
        for r, c in swap:
            if board[r][c] == 1:
                board[r][c] = 0
            else:
                board[r][c] = 1
