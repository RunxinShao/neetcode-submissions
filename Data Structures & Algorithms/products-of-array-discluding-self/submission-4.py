class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0]*len(nums)
        #prefix product
        prefix = [0] * len(nums)
        prefix[0] = 1
        for i in range(len(nums)):
            if i > 0:
                prefix[i] = prefix[i-1]*nums[i-1]
        suffix = 1
        #for i,x in enumerate(reversed(nums))
        for i in range(len(nums)-1,-1,-1):
            res[i] = suffix * prefix[i]
            suffix *= nums[i]
        return res




            