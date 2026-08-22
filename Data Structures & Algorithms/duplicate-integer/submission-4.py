#input is an integer array
#output needs to be boolean
#return true when any value appears more than once
#thinking hashmap
#if they ask whether something has been seen before, a set is one of the first considerations

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        seen = set()

        for i in nums:
            if i in seen:
                return True
            else:
                seen.add(i)
        return False


