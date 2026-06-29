"""
PROBLEM: CHECK PRIME NUMBER
PLATFORM: GEEKSFORGEEKS
"""


class Solution:
    def isPrime(self, n):
        if n<=1:
            return False
        
        for i in range(2,n):
            if n%i==0:
                return False
        return True
        
print(Solution().isPrime(11))  # Output: True