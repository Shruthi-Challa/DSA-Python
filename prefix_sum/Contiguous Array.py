class Solution(object):
    def findMaxLength(self, nums):
        max_length = 0
        current_sum = 0
        prefix_map = {0:-1}

        for i in range(len(nums)):
            if nums[i] == 0:
                current_sum +=-1

            else:
                current_sum += 1

            if current_sum in prefix_map:

                length = i - prefix_map[current_sum]
                
                if length >= max_length:
                    max_length = max(max_length, length)

            else:
                prefix_map[current_sum] = i

        return max_length