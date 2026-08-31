class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = int(len(heights)-1)
        output = []

        while i < j:
            width = j - i
            length = min(heights[i], heights[j])
            cur = width * length
            output.append(cur)
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        return max(output)

        