class Solution:
    def candy(self, ratings: list[int]) -> int:
        n = len(ratings)

        # candies[i] = how many candies idx i gets
        candies = [1] * n

        # forward pass: handle increasing from i - 1 -> i
        for i in range(1, n):
            # i requires more candies than i - 1
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

            # elif ratings[i] <= ratings[i - 1]: i doesn't need more than i - 1
            # candies[i] = 1
        
        # backward pass: handle increasing from i -> i + 1
        for i in range(n - 2, -1, -1):
            # i requires more candies than i + 1
            if ratings[i] > ratings[i + 1]:
                # candies[i] either already has more than candies[i + 1]
                # or take candies[i + 1] + 1
                candies[i] = max(candies[i], candies[i + 1] + 1)

            # elif ratings[i] <= ratings[i + 1]: i doesn't need more than i + 1

        return sum(candies)