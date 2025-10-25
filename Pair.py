class pair_element:
    def sum(self,nums,target):
        lookup = {}
        for i,num in enumerate(nums):
            if target - num in lookup:
                return(lookup[target-num],i)
            lookup[num] = i
value = int(input("Enter the sum for which you want to make the sum "))
print("Index1 = %d,Index2 = %d "% pair_element().sum((10,20,30,40,50,60,70),value))