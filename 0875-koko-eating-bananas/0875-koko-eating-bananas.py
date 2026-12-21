class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def isPossible(k):
            totalhours=0
            for pile in piles:
                totalhours+=(pile+k-1)//k

                if totalhours>h:
                    return False
            return True
        
        low=1
        high=max(piles)
        ans=high

        while low<=high:
            mid=(low+high)//2

            if isPossible(mid):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans