#input is array of non integer numbers
#output is an integer but is amount of cumulative water trapped
#to be trapped needs to have space
class Solution:
    def trap(self, height: List[int]) -> int:
        i,j = 0,len(height) - 1
        left_max, right_max = height[i], height[j]
        output = 0
        while i < j:
            if height[i] < height[j]:
                i += 1
                left_max = max(left_max, height[i])
                output += left_max - height[i]
            else:
                j -= 1
                right_max = max(right_max, height[j])
                output += right_max - height[j]
        return output


        