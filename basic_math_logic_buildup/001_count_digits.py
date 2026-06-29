"""
PROBLEM: COUNT DIGITS
PLATFORM: CODE NINJAS
"""
def countDigit(n: int) -> int:
   count=0
   while n>0:
      count+=1
      n=n//10
   return count
   
print(countDigit(12345))  # Output: 5

