#input is integer array nums
#output is list, can be nested
#triplets where all 3 nums == 0, cnt duplicate them, but any order is fine

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) < 3:
            return []
        nums = sorted(nums)
        target = 0
        cur_sum = 0
        output = []

        for i in range(len(nums)-1):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            j = int(len(nums)-1)
            look_for = target - nums[i]
            new_idx = i + 1
            while new_idx < j:
                cur_sum = nums[new_idx] + nums[j]
                if cur_sum == look_for:
                    output.append([nums[i], nums[new_idx], nums[j]])
                    new_idx += 1
                    j -= 1
                    while new_idx < j and nums[new_idx] == nums[new_idx - 1]:
                        new_idx += 1
                if cur_sum > look_for:
                    j -= 1
                if cur_sum < look_for:
                    new_idx += 1
        return output
