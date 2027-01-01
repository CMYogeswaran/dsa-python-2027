class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n1,n2=len(word1), len(word2)
        res=[]
        i=0
        while i<n1 or i<n2:
            if i<n1:
                res.append(word1[i])
            if i<n2:
                res.append(word2[i])
            i+=1
        return "".join(res)