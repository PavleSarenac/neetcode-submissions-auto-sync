class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbersSet = set(nums)
        longestConsecutiveSequence = 0
        
        for number in numbersSet:
            isNumberSequenceStart = (number - 1) not in numbersSet
            if not isNumberSequenceStart:
                continue

            sequenceLength = 1
            while (number + 1) in numbersSet:
                sequenceLength += 1
                number += 1
            longestConsecutiveSequence = max(longestConsecutiveSequence, sequenceLength)

        return longestConsecutiveSequence