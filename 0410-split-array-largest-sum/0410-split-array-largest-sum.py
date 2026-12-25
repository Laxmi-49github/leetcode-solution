class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        def isPossible(capacity):
            subarrays=1
            current_sum=0
            for num in nums:
                if current_sum+num<=capacity:
                    current_sum+=num
                else:
                    subarrays+=1
                    current_sum=num
            return subarrays<=k
        
        low=max(nums)
        high=sum(nums)
        ans=high

        while low<=high:
            mid=(low+high)//2

            if isPossible(mid):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans