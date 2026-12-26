class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        s1_freq = [0] * 26
        freq = [0] * 26
        l = 0

        for c in range(len(s1)):
            s1_freq[ord(s1[c]) - ord('a')] += 1
        
        for r in range(len(s2)):
            freq[ord(s2[r]) - ord('a')] += 1

            if r - l + 1 > len(s1):
                freq[ord(s2[l]) - ord('a')] -= 1
                l += 1

            if s1_freq == freq:
                return True
        
        return False