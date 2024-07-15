import math
import sys

# import numpy as np

def get_input():
    user_input = input()
    # print(user_input)
    return(user_input)



def get_inputs():
    print("T")
    num_cases =int(get_input())
    data = []
    
    for i in range(num_cases):
        print("N")
        num_classes = int(get_input())
        arr = []
        # print("data:")
        classes_input = get_input().split()
        for item in classes_input:
            arr.append(int(item))
        data.append(arr)
    print(data)
    return(data)

outputs = []
arrs = get_inputs()
# # print(f"arrays{arrs}")
for array in arrs:
    
    arr = array
    print(arr)
    N = len(arr)
    maxOutput = N - 1
    maxval = 0
    for i in arr:
        if i > maxval:
            maxval = i
    
    # medval = np.median(arr)

    change = 0
    arr = array
    print(arr)
    #check equality
    avgs = []
    # for i in range(N):
        # avgs.append(avg)
    if (sum(arr) == N):
        outputs.append(0) 
        continue
    cursor = 0
    for i in range(maxOutput):
        print(f"{cursor} -- {arr[cursor]}")
        print(f"array{arr}")
        if(arr[cursor]>maxval):
            change = N-1
            break

        if(arr[cursor] == maxval):
            if (cursor+1) != (len(arr)-1):
                cursor += 1
        elif(arr[cursor + 1] == maxval):
             if (cursor+1) != (len(arr)-1):
                #do nothing
                pass

        

        elif((arr[cursor] != maxval) & arr[cursor] != maxval):
            if(arr[0] <= arr[1]):
                a = arr[cursor] + arr[cursor + 1]
                arr.pop(cursor)
                
                arr[cursor] = a
                print(f"new array{arr}")
                change += 1
                print("change"+str(change))
            
    outputs.append(change)
    # print(f"final array: {arr}\n\n")
# print("___________")
for output in outputs:
    print(output)
                
    














    # distinct_nums = [minval ,]
    # index = 0
    # a = 0
    # while(a != N):
        
    #     num_vals = arr.count(distinct_nums[index])
    #     a += num_vals
    #     print(distinct_nums[index], num_vals, a, N, index)

    #     if (a == N):
    #         break
    #     index += 1
    #     distinct_nums.append(arr[a])

    # print(distinct_nums)
    
    



    # print("error")
