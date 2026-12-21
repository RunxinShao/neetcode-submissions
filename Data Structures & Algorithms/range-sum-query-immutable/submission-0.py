class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = nums
        self.prefix = [0]*len(nums)
        self.prefix[0] = nums[0]
        for i,x in enumerate(nums):
            self.prefix[i] = x + self.prefix[i-1]



    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right]-self.prefix[left]+self.nums[left]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)