class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_len = 0
        output = []
        for i in range(len(nums)-k+1):
            current_win = nums[i:i+k]
            max_len = max(current_win)
            output.append(max_len)
        return output
        