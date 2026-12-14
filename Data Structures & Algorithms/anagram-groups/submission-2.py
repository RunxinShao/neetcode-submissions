class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)
        for string in strs:
            string_sorted =str(sorted(string))
            res[string_sorted].append(string)
        return list(res.values())


            
        
