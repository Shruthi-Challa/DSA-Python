class Solution:
    def generateParenthesis(self, n):
        res = []

        def backtrack(curr="", open=0, close=0):

            if open == n and close == n:
                res.append(curr)
                return

            if open < n:
                backtrack(curr + "(" , open + 1, close)

            if close < open:
                backtrack(curr + ")" , open, close + 1)

        backtrack()
        return res