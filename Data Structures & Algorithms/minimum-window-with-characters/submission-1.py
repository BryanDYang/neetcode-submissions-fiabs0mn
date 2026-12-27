class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # sliding windows find the min window substring
        # iterate all the way until the end of the string s
        # update, if any, the res of strings index of the s
        # when found the count of the string have == need then
        # move the l until the condition is invalid
        # move again the r until the condition is met
        # repeat the process until find the valid window or out of bound for r pointer
        # need to keep have and need counters for upper and lower case letters
        # possibly have a separate function to check this?

        l = 0
        have = 0
        have_hashmap = [0] * 52
        need_hashmap = [0] * 52

        # base case
        if len(t) > len(s) or t == "":
            return ""

        # populate need hashamp:
        for ch in t:
            need_hashmap[self.ordCalc(ch)] += 1
        
        need = sum(1 for count in need_hashmap if count > 0)
        res = [-1, -1]
        res_len = float("inf")

        # iterate 
        for r in range(len(s)):
            c = s[r]
            idx = self.ordCalc(c)
            have_hashmap[idx] += 1

            # if we found need increment have by 1
            if need_hashmap[idx] > 0 and have_hashmap[idx] == need_hashmap[idx]:
                have += 1

            # when have is met the need
            while have == need:
                # update result if this window is smaller
                if (r - l + 1) < res_len:
                    res = [l, r]
                    res_len = r - l + 1
                
                # decrement have_hashmap
                l_idx = self.ordCalc(s[l])
                have_hashmap[l_idx] -= 1
                if need_hashmap[l_idx] > 0 and have_hashmap[l_idx] < need_hashmap[l_idx]:
                    have -= 1
                # move the left pointer
                l += 1

        return s[res[0]:res[1] + 1] if res_len != float("inf") else ""

        
    def ordCalc(self, c):
        if c.islower():
            return ord(c) - ord('a')
        else:
            return ord(c) - ord('A') + 26