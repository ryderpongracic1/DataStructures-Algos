class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:

        # Clear each row
        for row in range(9):
            seen = set()
            for col in range(9):
                if board[row][col] == '.':
                    continue

                if board[row][col] in seen:
                    return False

                seen.add(board[row][col])

        # Clear each col
        for col in range(9):
            seen = set()
            for row in range(9):
                if board[row][col] == '.':
                    continue

                if board[row][col] in seen:
                    return False

                seen.add(board[row][col])

        # Clear each 3x3
        for box in range(9):
            seen = set()

            # normalize coordinates to 3x3
            box_r = (box // 3) * 3 # 3x3: [0,0,0], [3,3,3], [6,6,6]
            box_c = (box % 3) * 3 # 3x3: [0,3,6], [0,3,6], [0,3,6]
            for cell in range(9):
                r = box_r + cell // 3
                c = box_c + cell % 3
                if board[r][c] == '.':
                    continue
                if board[r][c] in seen:
                    return False

                seen.add(board[r][c])

        return True