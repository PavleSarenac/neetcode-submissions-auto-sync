class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        positionAndSpeedPairs = [(position[i], speed[i]) for i in range(len(position))]
        positionAndSpeedPairs.sort(reverse=True)

        numberOfFleets = 1
        previousRemainingTime = (target - positionAndSpeedPairs[0][0]) / positionAndSpeedPairs[0][1]
        for i in range(1, len(positionAndSpeedPairs)):
            remainingDistance = target - positionAndSpeedPairs[i][0]
            remainingTime = remainingDistance / positionAndSpeedPairs[i][1]
            if remainingTime > previousRemainingTime:
                numberOfFleets += 1
                previousRemainingTime = remainingTime

        return numberOfFleets