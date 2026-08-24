#input array of nums that is not in order
#output an integer which is the length of longest consec seq that can be formed
#sort, two pointer, if j is +1 of i, continue, if not advance i
#

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        best_length = 0
        # for i in nums:
        #     if i not in seen:
        #         seen.add(i)
        for i in nums:
            if (i - 1) not in seen:
                current_num = i
                current_length = 1
                for _ in range(len(nums)):
                    if (current_num + 1) in seen: 
                        current_length += 1
                        current_num += 1
                if current_length > best_length:
                    best_length = current_length
        return best_length
        