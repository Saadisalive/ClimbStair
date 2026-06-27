def ways(stair):
    #base cases
    if stair < 0:
        return 0
    if stair == 0:
        return 1
    
    #main part
    twosteps = 0
    if stair >= 2:
        twosteps = ways(stair- 2)
    onestep = ways(stair - 1)
    return twosteps + onestep

#asking user
stair = int(input("Enter number of steps : "))
print("Number of ways to climb :", ways(stair))