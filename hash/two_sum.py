class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        h = {}
        n = len(nums)
        
        # 遍历 nums
        for i in range(n): 
            com = target - nums[i] # 补数
            
            # 查表
            if com in h: 
                return [h[com], i]
            
            h[nums[i]] = i

        return []