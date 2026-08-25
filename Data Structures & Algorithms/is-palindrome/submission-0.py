class Solution:
    def isPalindrome(self, s: str) -> bool:
        s2 = []
        for i in s:
            if i.isalnum() == True:
                s2.append(i.lower())
        
        i,j = 0, int(len(s2) -1)
        mid = len(s2) // 2
        for _ in range(mid):
            if s2[i] != s2[j]:
                return False
            else:
                i += 1
                j -= 1
        return True