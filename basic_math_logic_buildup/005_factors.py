"""
PROBLEM: COUNT FACTORS
PLATFORM: GEEKSFORGEEKS"""


from math import sqrt
class Solution:
    def countFactors(self, n):
        result=[]
        for i in range(1,n//2+1):
            if n%i==0:
                result.append(i)
        result.append(n)
        return len(result)

print(Solution().countFactors(12))  # Output: 6