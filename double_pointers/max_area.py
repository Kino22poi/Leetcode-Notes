class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        l, r = 0, n-1 # 双指针位于两端
        a = 0

        while l < r:
            cur = min(height[l], height[r]) * (r-l)
            a = max(a, cur)

            # 指向高度较矮的指针
            if height[l] <= height[r]:
                l += 1
            else:
                r -= 1

        return a