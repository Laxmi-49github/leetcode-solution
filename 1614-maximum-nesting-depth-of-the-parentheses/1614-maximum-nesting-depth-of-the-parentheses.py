class Solution:
    def maxDepth(self, s: str) -> int:
        balance=0
        max_depth=0
        for ch in s:
            if ch=="(":
                balance+=1
                max_depth=max(balance,max_depth)
            
            if ch==")":
                balance-=1
        
        return max_depth
        