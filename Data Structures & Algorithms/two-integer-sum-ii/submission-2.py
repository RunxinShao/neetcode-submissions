class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #题目要拿到两数之和=target的下标
        #要求额外空间复杂度为O1所以不能用hashmap
        #因为数组已经increasing order排好序了，所以用双向双指针
        #如果两数之和太小，就移动左指针，太大就移动右指针
        
        left = 0
        right = len(numbers)-1
        while left < right:
            if numbers[left] + numbers[right] < target:
                left +=1
            elif numbers[left] + numbers[right] > target:
                right -=1
            else:
                return [left+1,right+1]
        return None
            

