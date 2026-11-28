class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = 1
        postfix = 1
        output = []
        output.append(1)
        for i in range(len(nums)):
            if i != 0:
                output.append(prefix)
            prefix = prefix * nums[i]
        
        for j in range(len(nums) - 1, -1, -1):
            output[j] = postfix * output[j]
            postfix = postfix * nums[j]

        return output
            

            
        

        



        