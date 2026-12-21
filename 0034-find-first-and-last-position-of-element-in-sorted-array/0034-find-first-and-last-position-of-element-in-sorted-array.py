class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        left = self.BinarySearch(nums , target , True)
        right = self.BinarySearch(nums , target , False)
        return [left , right]

    def BinarySearch(self, nums , target , leftBiased):
        l , r = 0 , len(nums) -1
        
        i=-1
        while l <=r:
            m = (l+r) //2
            if target > nums[m]:
                l = m+1
            elif target < nums[m]:
                r = m-1
            else:
                i = m
                if leftBiased:
                    r = m-1
                else:
                    l = m +1
        return i

        