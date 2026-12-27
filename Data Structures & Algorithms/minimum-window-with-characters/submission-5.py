class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # base case
        if len(s) < len(t):
            return ""
        
        tCount, window = {}, {}

        # find tCount
        for ch in t:
            tCount[ch] = tCount.get(ch, 0) + 1
        
        # initialize variables for
        # window loop
        have, need = 0, len(tCount)
        res, resLen = [-1, -1], float("infinity")
        l = 0
        for r, ch in enumerate(s):
            window[ch] = window.get(ch, 0) + 1

            if window[ch] == tCount.get(ch, 0):
                have += 1
            
            while have == need:
                if r - l + 1 < resLen:
                    resLen = r - l + 1
                    res = [l, r]
                
                window[s[l]] -= 1
                if window[s[l]] < tCount.get(s[l], 0):
                    have -= 1
                l += 1
        
        l, r = res
        return s[l:r + 1] if resLen != float("infinity") else ""
