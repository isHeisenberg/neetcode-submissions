class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # 0123456
        # zxyzxyz
        # {z0 x1 y2} l=0, r=2
        # z:3 
        # {z3 x1 y2} l=1, r=3

        seen = {}
        max_len = 0
        l = r = 0
        for r, ch in enumerate(s):
            if ch in seen and seen[ch] >= l:
                l = seen[ch] + 1
            seen[ch] = r
            max_len = max(max_len, r - l + 1)
        return max_len






