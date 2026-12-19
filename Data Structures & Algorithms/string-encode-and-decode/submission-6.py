class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append('/')
            res.append(s)
        return "".join(res)
            
    def decode(self, s: str) -> List[str]:
        res = []

        i = 0
        while i < len(s):
            # 拿到length
            j = i
            while s[j] != '/':
                j+=1
            length = int(s[i:j])

            #拿到substring
            start = j+1
            end = j+1+length
            res.append(s[start:end])
            
            # 更新index
            i= end
        return res

