class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        h = {}

        for s in strs:
            # 根据字符 tuple 哈希
            key = tuple(sorted(s))
            
            # 添加到对应 key
            if key in h:
                h[key].append(s)
            else:
                h[key] = [s]
        
        return list(h.values())