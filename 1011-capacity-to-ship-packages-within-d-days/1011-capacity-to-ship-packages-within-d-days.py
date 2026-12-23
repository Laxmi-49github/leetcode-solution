class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        def isPossible(capacity):
            days_needed=1
            current_load=0
            for weight in weights:
                if current_load+weight<=capacity:
                    current_load+=weight
                else:
                    days_needed+=1
                    current_load=weight
            return days_needed<=days
        
        low=max(weights)
        high=sum(weights)
        ans=high
        while low<=high:
            mid=(low+high)//2

            if isPossible(mid):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans