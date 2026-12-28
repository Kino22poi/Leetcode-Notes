class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # 排序
        nums.sort()
        res = []
        n = len(nums)

        for i in range(n-2): # 只需要到 n-2
            # 去重
            if i > 0 and nums[i] == nums[i-1]:
                continue

            l, r = i+1, n-1
            # 根据比较移动双指针
            while l < r:
                s = nums[i] + nums[l] + nums[r]

                if s < 0:
                    l += 1
                elif s > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    while l < r and nums[r] == nums[r+1]:                    
                        r -= 1

        return res