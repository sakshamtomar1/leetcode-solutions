class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        pref_prod=[1]*len(nums)
        suff_prod=[1]*len(nums)

        product=1
        for i in range(len(nums)):
            pref_prod[i]=product
            product*=nums[i]

        product=1
        for i in range(len(nums)-1,-1,-1):
            suff_prod[i]=product
            product *=nums[i]
        ans=[pref_prod[i] * suff_prod[i] for i in range(len(nums))]
        return ans