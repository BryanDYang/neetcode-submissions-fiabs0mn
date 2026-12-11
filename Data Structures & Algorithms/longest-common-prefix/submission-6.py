class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""

        # compare first str as reference (common)
        for i in range(len(strs[0])):
        # iterate through the strs to compare all
            for s in strs:
        # add each prefix until the condition like out of bound or 
        # prefix not being the same to return
                if i == len(s) or s[i] != strs[0][i]:
                    return res
            res += strs[0][i]
        return res