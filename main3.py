#tuple tuple tuples tuples tuples tuples tuples tuples tuples tuples
class sum_tuple:
    #main method it gonna do everything 67
    def main(self,nums,target):
        #an empty dict
        lookup={}
        #iterate through the tuple
        for i,num in enumerate(nums):
            if target-num in lookup: #target number- the number in the tuple
                return (lookup[target-num],i)
            #add the sum into the dict
            lookup[num]=i
#take the user input 
value=int(input("Enter the sum and i'll try to find the 2 from the tuple :D"))
print("index1=%d,index2=%d"% sum_tuple().main((10,20,30,40,50,60,70),value))
a=70-3
print(a)