class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) < 1:
            return 0
        numSet = set(nums)
        maxCount = 1
        count = 0
        for num in nums:
            if num-1 in numSet:
                continue
            else:
                end = False
                count = 1
                curr = num+1
                while end is False:
                    if curr in numSet:
                        curr +=1
                        count += 1
                    else:
                        end = True
                if count > maxCount:
                    maxCount = count
        return maxCount






            

        