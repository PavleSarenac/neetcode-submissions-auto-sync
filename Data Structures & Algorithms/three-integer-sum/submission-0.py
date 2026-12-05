class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        
        triplets = []
        for numberOneIndex in range(len(nums) - 2):
            if nums[numberOneIndex] > 0:
                break

            if numberOneIndex > 0 and nums[numberOneIndex] == nums[numberOneIndex - 1]:
                continue

            numberTwoIndex = numberOneIndex + 1
            numberThreeIndex = len(nums) - 1
            while numberTwoIndex < numberThreeIndex:
                tripletSum = nums[numberOneIndex] + nums[numberTwoIndex] + nums[numberThreeIndex]
                if tripletSum < 0:
                    numberTwoIndex += 1
                elif tripletSum > 0:
                    numberThreeIndex -= 1
                else:
                    triplets.append([nums[numberOneIndex], nums[numberTwoIndex], nums[numberThreeIndex]])
                    numberTwoIndex += 1
                    numberThreeIndex -= 1
                    while nums[numberTwoIndex] == nums[numberTwoIndex - 1] and numberTwoIndex < numberThreeIndex:
                        numberTwoIndex += 1
                    while nums[numberThreeIndex] == nums[numberThreeIndex + 1] and numberTwoIndex < numberThreeIndex:
                        numberThreeIndex -= 1

        return triplets