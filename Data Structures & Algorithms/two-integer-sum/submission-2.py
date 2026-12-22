class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dict = {}
        for i in range(len(nums)):
            num = nums[i]
            if target - num in num_dict:
                return([num_dict[target-num], i])
            else:
                num_dict[num] = i
            