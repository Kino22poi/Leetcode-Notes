from collections import defaultdict
from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        h = defaultdict(int, {0: 1})
        prefix = 0
        cnt = 0

        # 遍历数组，先查后存
        for i in range(len(nums)):
            prefix += nums[i] # 更新前缀和
            if prefix-k in h:
                cnt += h[prefix-k]

            h[prefix] += 1  # 更新哈希表
                
        return cnt