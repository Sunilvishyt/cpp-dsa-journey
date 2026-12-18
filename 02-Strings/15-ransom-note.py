#O(n)
#O(n)

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        count = {}

        for char in magazine:
            count[char] = count.get(char, 0) + 1
        
        for char in ransomNote:
            existing_count = count.get(char)
            if not existing_count or existing_count <= 0:
                return False
            else :
                count[char] = existing_count - 1
        
        return True
        
