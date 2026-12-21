class Solution:
    #最长连续序列：数值连续并递增并且只+1，但不要求原数组位置相邻，且不需要保持相对顺序（反着来也行，所以也不是子序列e.g.【3，1，2】的结果是【1，2，3】）。
    #解法：hashset
    #最长连续递增子数组：数值连续并递增，且原数组中位置必须相邻（子数组）。
    #解法：一次遍历
    #最长递增子序列：数值不必连续，只要递增（+），但不要求原数组位置相邻（子序列）
    #解法：动态规划
    #最长无重复字符子串：字符位置必须相邻，且不能重复
    #解法：滑动窗口
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set()
        for num in nums:
            hashset.add(num)
        
        res = 0
        for num in nums:
            if num-1 in hashset:
                continue
            cur = 0
            temp = num
            while temp in hashset:
                cur += 1
                res = max(res,cur)
                temp+=1

        return res