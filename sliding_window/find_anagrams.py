from collections import defaultdict

class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        res = []
        h, g = defaultdict(int), defaultdict(int)
        l, r = 0, len(p)-1 # r-l+1 = len(p)
        p_set = set(p) # 优化查找
        
        if len(s) < len(p):
            return []

        for i in range(len(p)):
            h[p[i]] += 1
            g[s[i]] += 1

        while r < len(s):
            # 每次滑动窗口时先更新计数器
            if l > 0:
                g[s[l-1]] -= 1
                g[s[r]] += 1

            if s[r] in p_set:
                is_anagrams = True

                # 直接按照 h.keys() 比较
                for i in h:
                    if h[i] != g[i]:
                        is_anagrams = False
                        break

                if is_anagrams:
                    res.append(l)

            l += 1
            r += 1

        return res