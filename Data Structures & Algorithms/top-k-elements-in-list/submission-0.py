#input is two items
#an integer array nums and an integer k
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        for number in nums:
            if number in seen:
                seen[number] += 1
            else:
                seen[number] = 1

        buckets = [[] for _ in range(len(nums) + 1)]
        output = []
        for number, count in seen.items():
            buckets[count].append(number)

        for freq in range(len(buckets) -1, 0, -1):
            for number in buckets[freq]:
                output.append(number)

                if len(output) == k:
                    return output


        