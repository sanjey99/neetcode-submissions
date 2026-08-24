

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        best_length = 0
        for i in seen:
            if (i - 1) not in seen:
                current_num = i
                current_length = 1
                while current_num + 1 in seen: 
                    current_length += 1
                    current_num += 1
                if current_length > best_length:
                    best_length = current_length
        return best_length
        