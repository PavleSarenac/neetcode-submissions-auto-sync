class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        positionAndSpeedPairs = [(position[i], speed[i]) for i in range(len(position))]
        positionAndSpeedPairs.sort()

        stack = []
        for position, speed in positionAndSpeedPairs:
            remainingDistance = target - position
            remainingTime = remainingDistance / speed
            while stack and remainingTime >= stack[-1]:
                stack.pop()
            stack.append(remainingTime)

        return len(stack)