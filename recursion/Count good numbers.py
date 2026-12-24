class Solution:
    def countGoodNumbers(self, n: int) -> int:

        MOD =10**9 + 7

        even = (n+1)//2
        odd = (n)//2

        a=pow(5, even, MOD)

        b = pow(4, odd, MOD)

        return (a * b) % MOD