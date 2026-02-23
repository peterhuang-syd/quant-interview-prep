# Problem 1: Two Sum
# Task: return the indices of two numbers that add up to target.
# Idea: use a dictionary (hash map) to remember numbers we have seen.

def two_sum(nums, target):
    seen = {}  # number -> index

    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i

    return []  # if no solution (some problems guarantee a solution)


print(two_sum([2, 7, 11, 15], 9))  # expected output: [0, 1]
