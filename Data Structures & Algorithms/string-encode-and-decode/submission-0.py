
class Solution:
    
    separator = '#'
    def encode(self, strs: List[str]) -> str:
        encoded_list = []
        for item in strs:
            length = len(item)
            item = str(length) + self.separator + item
            encoded_list.append(item)
        encoded_string = "".join(encoded_list)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_list = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != self.separator:
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            one_string = s[i:j]
            decoded_list.append(one_string)
            i = j
        return decoded_list

