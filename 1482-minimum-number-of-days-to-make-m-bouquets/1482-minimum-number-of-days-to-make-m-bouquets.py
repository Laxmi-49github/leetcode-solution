class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        n=len(bloomDay)

        if m*k > n:
            return -1
        
        def isPossible(day):
            flowers=0
            bouqets=0

            for bloom in bloomDay:
                if bloom <=day:
                    flowers+=1
                else:
                    flowers=0
                
                if flowers ==k:
                    bouqets+=1
                    flowers=0
                
                if bouqets>=m:
                    return True
            return False
        
        low=min(bloomDay)
        high=max(bloomDay)
        ans=high
        while low<=high:
            mid=(low+high)//2
            if isPossible(mid):
                ans=mid
                high=mid-1
            else:
                low=mid+1
        
        return ans