nums=[1,2,1,1,1,3,3,1,2,4,5,55,6]
hash_map={}
n=len(nums)
for i in range(0,n):
    hash_map[nums[i]]=hash_map.get(nums[i],0)+1
print(hash_map)