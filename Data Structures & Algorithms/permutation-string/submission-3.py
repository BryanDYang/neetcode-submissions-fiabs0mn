class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        l = 0
        s1_freq = [0] * 26
        freq = [0] * 26

        # get the s1 freq
        for c in range(len(s1)):
            s1_freq[ord(s1[c]) - ord('a')] += 1

        # move through the s2 
        for r in range(len(s2)):
            freq[ord(s2[r]) - ord('a')] += 1

            # shrink window if it exceeds len(s1)
            if r - l + 1 > len(s1):
                freq[ord(s2[l]) - ord('a')] -= 1
                l += 1

            # check if current window matches s1
            if s1_freq == freq:
                return True
        
        return False