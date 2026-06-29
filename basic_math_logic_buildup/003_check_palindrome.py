"""
PROBLEM: CHECK PALINDROME
PLATFORM: LEETCODE
"""
class Solution:
    def isPalindrome(self, x: int) -> bool:
        num=x
        result=0
        if x<0:
            return False

        while num>0:
            ld=num%10
            result=(result*10)+ld
            num=num//10
        

        return result==x