import io
from statistics import mode


def remove_values_from_list(the_list, val):
   return [value for value in the_list if value != val]

def least_common(lst):
    return min(set(lst), key=lst.count)

def solution(filename):
    sol=1;
    nums=[];
    with open(filename, 'r') as infile:
        for line in infile:
            x = int(line)
            nums.append(x);

    for i in range(0,3):
        #y = mode(nums)
        y = least_common(nums)
#        print('mode is ', y)
        sol = sol*y
        nums = remove_values_from_list(nums, y)

    print(sol)
            

solution('sample.txt')
solution('input.txt')
