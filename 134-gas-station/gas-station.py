class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        # not enough gas present to make a loop
        if sum(gas) - sum(cost) < 0:
            return -1

        n = len(gas)

        start = 0
        curr = 0 # current gas tank

        # must start at an idx with positive gas surplus
        for i in range(n):
            # gas surplus/deficit of gas-cost at idx i
            curr += gas[i] - cost[i]

            # curr == 0 means we reach next station with no banked gas
            # curr > 0 means we reach next station with extra gas
            # negative means this start will fail
            if curr < 0:
                curr = 0
                # reset tank & try new start
                start = i + 1
                # skip to i + 1: cycle has to pass this failed stretch,
                # so must start later to accumulate banked gas

        # solution is present: sum(gas) - sum(cost) >= 0: greedy
        return start
