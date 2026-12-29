class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        ROWS, COLS = len(board), len(board[0])

        # Live: 2 or 3 live neighbors = survives, else dies
        # Dead: 3 live neighbors: becomes live
        # Transitions only depend on # of live neighbors

        # Encode current state and next state into bits:
        # Bit 0 (cell & 1): original, Bit 1 (cell >> 1): next state
        # 0 = 00 Dead->Live, 1 = 01 Live->Dead
        # 2 = 10 Dead->Live, 3 = 11 Live->Live
        #   & 01 = 1           & 01 = 1
        

        # 8 neighbor directions
        dirs = [(-1, -1), (-1, 0), (-1, 1),
                (0, -1),           (0, 1),
                (1, -1), (1, 0), (1, 1)]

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

                    # always reads original state
                    count += board[nr][nc] & 1

                # live cell will die
                if board[r][c] == 1 and count in (2,3):
                    # 01 OR 10 = 0
                    board[r][c] |= 2

                # dead cell will become live
                elif board[r][c] == 0 and count == 3:
                    # 00 OR 10 = 10
                    board[r][c] |= 2

        # Second pass: apply update simulatenously
        for r in range(ROWS):
            for c in range(COLS):
                board[r][c] >>= 1
                # 0: 00 >> 1 = 0
                # 1: 01 >> 1 = 0
                # 2: 10 >> 1 = 1
                # 3: 11 >> 1 = 1
