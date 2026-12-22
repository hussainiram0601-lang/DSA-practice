class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        d_to_c = {
            '2': 'abc',
            '3' :'def',
            '4':'ghi',
            '5':'jkl',
            '6':'mno',
            '7':'pqrs',
            '8':'tuv',
            '9':'wxyz'
        }

        res = []
        def dfs(i , curST):
            if len(curST) == len(digits):
                res.append(curST)
                return 
            for c in d_to_c[digits[i]]:
                dfs(i+1 , curST+c)

        if digits:
            dfs(0, "")

        return res 
        