#input is numbers array and target integer
#

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        j = int(len(numbers) -1)
        i = 0
        cur_sum = 0
        while i != j:
            cur_sum = numbers[i] + numbers[j]
            if cur_sum == target:
                return [i+1,j+1]
            if cur_sum > target:
                j -= 1
            cur_sum = numbers[i] + numbers[j]
            if cur_sum < target:
                i += 1