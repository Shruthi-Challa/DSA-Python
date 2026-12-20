class Solution:    
    def myPow(self, x, n):
        if n == 0:
            return 1

        result = 1
        power = n

        if n < 0:
            power = -n

        while power > 0:
            if power % 2 == 1:
                result *= x

            x*=x
            power = power // 2

        return result if n > 0 else 1/result