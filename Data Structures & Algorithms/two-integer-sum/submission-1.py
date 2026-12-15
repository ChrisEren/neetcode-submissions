class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index = {}
        for i in range(len(nums)):
            index[nums[i]] = i

        for i in range(len(nums)):
            need = target - nums[i]
            if need in index and index[need] > i:
                return [i, index[need]]