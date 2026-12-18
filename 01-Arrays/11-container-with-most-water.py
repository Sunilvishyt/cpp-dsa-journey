#T.C. O(n)
#S.C. O(1)

class Solution:
    def maxArea(self, height: list[int]) -> int:
        i,j = 0, len(height)-1
        max_area = 0

        while i < j:
            area = (j-i) * min(height[i], height[j])
            max_area = max(max_area, area)

            if height[i] < height[j]:
                i+=1
            else:
                j-=1
        
        return max_area

        
