class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        j = 1
        solution = []
        while j < len(nums):
            for i in range(len(nums)):
                if nums[i] + nums[j] == target and i != j:
                    solution.append(i)
                    solution.append(j)
                    solution.sort()
                    return solution
                i += 1
            j += 1