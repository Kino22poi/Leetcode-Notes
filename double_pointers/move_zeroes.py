class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k = 0

        # 先填非零序列
        for i in nums:
            if i != 0:
                nums[k] = i
                k += 1

        # 再根据长度差补零
        for i in range(k, len(nums)):
            nums[i] = 0