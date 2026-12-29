class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        # every cell at (r, c) goes to (c, n - 1 - r)
        n = len(matrix)

        # 1. Reverse vertically: flip rows: (r, c) -> (r,n - 1 - c)
        i = 0
        j = n - 1
        while i < j:
            matrix[i], matrix[j] = matrix[j], matrix[i]
            i += 1
            j -= 1

        # 2. Transpose matrix: (r, n - 1 - c) -> (c, n - 1 - r)
        for r in range(n):
            # loop above main diagonal: upper triangle
            for c in range(r + 1, n):
                matrix[r][c],  matrix[c][r] = matrix[c][r], matrix[r][c]
        