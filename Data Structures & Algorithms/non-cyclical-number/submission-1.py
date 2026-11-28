class Solution:
    def isHappy(self, n: int) -> bool:
        seenNumbers = set()
        currentNumber = n
        
        while True:
            squareDigitsSum = 0
            while currentNumber:
                squareDigitsSum += (currentNumber % 10) ** 2
                currentNumber //= 10
            if squareDigitsSum == 1:
                return True
            if squareDigitsSum in seenNumbers:
                return False
            seenNumbers.add(squareDigitsSum)
            currentNumber = squareDigitsSum
            