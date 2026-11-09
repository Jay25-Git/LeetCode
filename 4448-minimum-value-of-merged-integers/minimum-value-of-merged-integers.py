class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        mini=1000000000000000
        for i in range(0, len(nums), 2):
            merge=str(nums[i])+str(nums[i+1])
            mini=min(mini,int(merge))
        return mini