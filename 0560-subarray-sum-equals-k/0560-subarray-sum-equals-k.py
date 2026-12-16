class Solution:
    def subarraySum(self, nums: List[int], target: int) -> int:
        prefix_sum=0
        count=0
        prefix_map={0:1}
        for num in nums:
            prefix_sum+=num

            required=prefix_sum-target

            if required in prefix_map:
                count+=prefix_map[required]
            
            if prefix_sum not in prefix_map:
                prefix_map[prefix_sum]=0
            
            prefix_map[prefix_sum]+=1
        return count
        