class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)

        for string in strs:
            string_sorted = "".join(sorted(string))
            hashmap[string_sorted].append(string)

        return list(hashmap.values())