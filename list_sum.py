#You’re given an array of numbers. You have to add up all the numbers and return the total. It’s pretty easy
#to do this with a loop. But how would you do this with a recursive function?

arrays = [2,4,6]
 
def addition(arr):
    if len(arr) == 1:
        first = arr[0]
        return first
    else:
        first = arr.pop(0)
        return first + addition(arr)




print(addition(arrays))