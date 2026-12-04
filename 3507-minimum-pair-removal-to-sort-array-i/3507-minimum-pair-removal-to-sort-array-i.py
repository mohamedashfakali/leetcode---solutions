class Solution:
    def minimumPairRemoval(self, nums: list[int]) -> int:
        ans=0
        while nums!=sorted(nums):
            sums=[nums[i]+nums[i+1] for i in range(len(nums)-1)]
            idx=sums.index(min(sums))
            nums[idx:idx+2]=[sums[idx]]
            ans+=1
        return ans