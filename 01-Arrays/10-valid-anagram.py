class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        ans = {}

        for char in s:
            existing = ans.get(char, False)
            if existing:
                ans[char] = existing + 1
            else:
                ans[char] = 1
            
        for char in t:
            existing = ans.get(char,False)
            if existing:
                if existing <= 0:
                    return False
                else :
                    ans[char] = existing - 1
            else:
                return False
        
        for char in ans.values():
            if char != 0:
                return False
            
        return True
        
