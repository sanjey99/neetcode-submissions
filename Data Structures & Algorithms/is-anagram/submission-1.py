#this is also a seen type of question but seems like u need split the string up
#input is two strings, output is boolean
#hashmap for first string, each unique letter is recorded, then additional letter is added
#to that count

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        count_s = {}
        count_t = {}

        for char in s:
            if char in count_s:
                count_s[char] += 1
            else:
                count_s[char] = 1

        for char in t:
            if char in count_t:
                count_t[char] += 1
            else:
                count_t[char] = 1

        if count_s == count_t:
            return True

        else:
            return False