
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hashmap = defaultdict(int)
        for c in s:
            
            hashmap[c] += 1
        for c in t:
            if c in hashmap:
                hashmap[c] -= 1
            else:
                return False
            if hashmap[c] <0:
                return False
        return True