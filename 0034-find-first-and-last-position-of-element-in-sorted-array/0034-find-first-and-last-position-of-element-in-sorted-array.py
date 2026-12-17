class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def bound(first):
            l=0
            r=len(nums)-1
            result=-1
            while l<=r:
                m=(l+r)//2
                if nums[m]==target:
                    result =m
                    
                    if first:
                        r=m-1
                    else:
                        l=m+1
                
                elif nums[m]<target:
                    l=m+1
                else:
                    r=m-1
            return result
        return [bound(True),bound(False)]       