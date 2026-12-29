class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        ROWS, COLS = len(board), len(board[0])

        # Live: 2 or 3 live neighbors = survives, else dies
        # Dead: 3 live neighbors: becomes live
        # Transitions only depend on # of live neighbors

        # Encode current state and next state with x % 2 == 1
        # 0: dead -> dead
        # 1: live -> dead
        # 2: dead -> live
        # 3: live -> live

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

                    # Live now: 1 % 2 == 3 % 2 == 1
                    if board[nr][nc] % 2 == 1:
                        count += 1

                # live cell will die encoded as 3
                if board[r][c] == 1 and count in (2,3):
                    board[r][c] += 2

                # dead cell will become live encoded as 2
                elif board[r][c] == 0 and count == 3:
                    board[r][c] += 2

        # Second pass: apply update simulatenously
        for r in range(ROWS):
            for c in range(COLS):
                # Dead: 0 // 2 == 1 // 2 = 0
                # Live: 2 // 2 == 3 // 2 = 0
                board[r][c] //= 2
