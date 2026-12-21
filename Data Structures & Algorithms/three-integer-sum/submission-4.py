class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 三个元素和为0.下标ijk互不相同，结果中不包括重复的triplet
        #先排序，固定第一个数，再用相向双指针寻找另外两个数，
        #相当于把问题转化为两数之和2
        #注意跳过重复值，避免产生重复三元组
        res = []
        nums.sort()
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left = i+1
            right = len(nums)-1
            while left < right:
                three_sum= nums[left]+nums[right]+nums[i]
                
                if three_sum==0:
                    res.append([nums[left],nums[right],nums[i]])
                    left+=1
                    right-=1
                    while nums[left] == nums[left-1] and left < right:
                        left +=1
                elif three_sum < 0:
                    left+=1
                else:
                    right-=1
                
        return res