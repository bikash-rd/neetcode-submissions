class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = {}
        for i in range(len(numbers)):
            complimentary = target - numbers[i]
            if complimentary in seen:
                return [seen[complimentary]+1,i+1]
            seen[numbers[i]] = i
        return False
        