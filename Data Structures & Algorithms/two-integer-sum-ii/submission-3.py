class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        output = []
        while (right > left):
            curr = numbers[right] + numbers[left]
            if curr > target:
                right -= 1
            elif curr < target:
                left += 1
            else:
                output.append(left + 1)
                output.append(right + 1)
                break
        return output

            
        