class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l, r = 0, 0

        k = 0
        while r < len(nums):
            nums[l] = nums[r]
            while r < len(nums) and nums[r] == nums[l]:
                r += 1 # r find next unique element
            # copy to l
            l += 1
            k += 1
        
        return k

