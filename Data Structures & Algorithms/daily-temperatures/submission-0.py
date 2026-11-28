class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)

        for temperatureIndex, temperature in enumerate(temperatures):
            if not stack or temperature <= temperatures[stack[-1]]:
                stack.append(temperatureIndex)
                continue
            while stack and temperatures[stack[-1]] < temperature:
                smallerTemperatureIndex = stack.pop()
                result[smallerTemperatureIndex] = temperatureIndex - smallerTemperatureIndex
            stack.append(temperatureIndex)

        return result