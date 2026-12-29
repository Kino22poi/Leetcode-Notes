from collections import defaultdict

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        l, r = 0, 0
        ch = defaultdict(int)

        while r < len(s):
            ch[s[r]] += 1 # s[r] 进窗口

            # 窗口内出现重复字符就收缩
            while ch[s[r]] > 1:
                ch[s[l]] -= 1
                l += 1

            res = max(res, r-l+1)
            r += 1

        return res