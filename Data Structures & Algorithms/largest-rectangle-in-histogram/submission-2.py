class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxRectangleArea = 0

        for barIndex in range(len(heights) + 1):
            while stack and (barIndex == len(heights) or heights[stack[-1]] >= heights[barIndex]):
                rectangleHeight = heights[stack.pop()]
                rectangleWidth = barIndex - stack[-1] - 1 if stack else barIndex
                rectangleArea = rectangleHeight * rectangleWidth
                maxRectangleArea = max(maxRectangleArea, rectangleArea)
            stack.append(barIndex)

        return maxRectangleArea