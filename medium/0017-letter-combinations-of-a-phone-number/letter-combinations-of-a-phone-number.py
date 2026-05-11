class Solution:
    def letterCombinations(self,digits):
        if not digits:
            return []
        
        phone = {
            '2': 'abc', '3': 'def', '4': 'ghi',
            '5': 'jkl', '6': 'mno', '7': 'pqrs',
            '8': 'tuv', '9': 'wxyz'
        }
        
        result = []
        
        def dfs(index, path):
            # If the combination is complete
            if index == len(digits):
                #This means we found a valid letter combination. 
                result.append(path)
                return
            
            possible_letters = phone[digits[index]]
            #possible letter combinations 
            for letter in possible_letters:
                dfs(index + 1, path + letter)
        
        dfs(0, "")
        return result
