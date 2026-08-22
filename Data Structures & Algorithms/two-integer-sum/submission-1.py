#input is an array nums and an integer target
#output is an array consisting of two indices that add up to the target number
#from the array


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for index, number in enumerate(nums):
            rem = target - number

            if rem in seen:
                return [seen[rem], index]

            seen[number] = index

        