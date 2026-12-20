class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        def isvalid(divisor):
            total=0
            for num in nums:
                total+=(num+divisor-1)//divisor

                if total >threshold:
                    return False
            return True
        
        low=1
        high=max(nums)
        ans=high
        while low<=high:
            mid=(low+high)//2

            if isvalid(mid):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans