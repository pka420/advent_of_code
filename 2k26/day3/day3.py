import io

def solution(filename):
    sol=1;
    map=[];
    i=0
    with open(filename, 'r') as infile:
        for line in infile:
            map.append([])
            map[i].extend(line.rstrip('\n'))
            i+=1
    
    squares = [];
    num_squares = 0
    for j in range(0,len(map)):
        for k in range(0,len(map[j])):
            print(map[j][k], end="")
        print()
    for j in range(0,len(map)):
        for k in range(0,len(map[j])):
            #print(map[j][k], end="")
            if(map[j][k] == '#'):
                # search for # in the adjacent row and col
                # if found, check for diagonal.
                print('found start at j, k', j, k)
                for x in range(j+1, len(map)):
                    if map[j][x] == '#' and map[x][k] == '#':
                        print('found hope at j, x', j, x)
                        if j+x < len(map) and k+x < len(map) and map[j+x][k+x] == '#':
                        # if found, append square, add square to the list.
                            num_squares += 1
                            print('found square at j, k', j, k)
                # done.
        #print()
    print(num_squares)

            

solution('sample.txt')
#solution('input.txt')
