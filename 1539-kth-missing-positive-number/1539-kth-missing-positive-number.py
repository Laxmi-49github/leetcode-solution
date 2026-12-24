class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        low=0
        high=len(arr)-1
        ans=len(arr)
        while low<=high:
            mid=(low+high)//2
            missing=arr[mid]-(mid+1)

            if missing>=k:
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return k+ans