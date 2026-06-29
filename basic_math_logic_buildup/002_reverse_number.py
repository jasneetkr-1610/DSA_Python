"""
PROBLEM: REVERSE A NUMBER
PLATFORM: LEETCODE
"""
class Solution:
    def reverse(self, x: int) -> int:
        num=abs(x)
        sign=-1 if x<0 else 1
        result=0
        while num>0:
            ld=num%10
            result=(result*10)+ld
            num=num//10
        result= result*sign
        
        if result<-2**31 or result>2**31-1:
            return 0
        return result
    
print(Solution().reverse(12345))  # Output: 54321