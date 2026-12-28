class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        h = set(nums)
        consec = 0

        # 先找到每段的开头，然后就开始数
        for i in h:
            if i-1 not in h:
                j = i
                
                while j + 1 in h:
                    j += 1
                
                consec = max(consec, j-i+1)

        return consec