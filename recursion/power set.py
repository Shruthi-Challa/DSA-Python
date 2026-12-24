class Solution:
    def powerSet(self, nums):
        result = []
        curr = []
        
        def backtrack(index, curr, result):

            if index == len(nums):
                result.append(curr[:])
                return
                
            #include
            curr.append(nums[index])
            backtrack(index + 1, curr, result)
            
            #exclude
            curr.pop()
            backtrack(index + 1, curr, result)

        backtrack(0, curr, result)
        return result