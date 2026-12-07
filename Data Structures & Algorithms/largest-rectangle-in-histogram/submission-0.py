class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxRectangleArea = 0

        currentHeight = 1
        remainingHeightExists = True

        while remainingHeightExists:
            currentWidth = 0
            remainingHeightExists = False
            for heightIndex, remainingHeight in enumerate(heights):
                if remainingHeight > 0:
                    currentWidth += 1
                    maxRectangleArea = max(maxRectangleArea, currentHeight * currentWidth)
                    heights[heightIndex] -= 1
                    remainingHeightExists = True
                else:
                    currentWidth = 0
            currentHeight += 1

        return maxRectangleArea