#input is array of strings output is array in sublists
#the sublist is all the anagrams 
#can return output in any order
#if u iterate through the array can get the string but still need to map it out
#edge cases can be single letter or none 

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        seen = {}

        for item in strs:
            sorted_item = tuple(sorted(item))
            seen.setdefault(sorted_item, []).append(item)

        return(list(seen.values()))

        