class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)==len(t):
            sort_s = "".join(sorted(s))
            sort_t = "".join(sorted(t))
            print(sort_s)
            for i in range(len(sort_s)):
                if sort_s[i] != sort_t[i]:
                    return False
            return True
        else:
            return False