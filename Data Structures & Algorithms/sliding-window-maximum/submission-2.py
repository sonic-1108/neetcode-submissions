class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        result = []
        maximum = max(nums[0:k])
        result.append(maximum)

        for left in range(1, len(nums) - k + 1):
            right = left + k - 1

            if nums[right] >= maximum:
                maximum = nums[right]

            elif nums[left-1] == maximum:
                maximum = max(nums[left:right+1])

            result.append(maximum)

        return result
        