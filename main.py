
states=input("Enter States separated by space: ").split(" ")
observations=input("Enter Observations separated by space: ").split(" ")

def probInput(listA: list ,listB :list):
    """
    input : x and y for a pirtucular distribution table to input by user
    output : x corss y 2d list storing the values
    """
    result=[]
    for i,I in enumerate(listA):
        row=[]
        for j,J in enumerate(listB):
            row.append(float(input(f"probability of {I} with {j} :")))
        result.append(row)
    return result

print("Enter Transtion probablitiy")
transition_table=probInput(states,states)

print("Enter Emmision probablitiy")
emmision_table=probInput(states,observations)

initial_prob={i:float(input
                      (f"Enter initail probablity for {i}: ")
                      ) for i in states}

sequence=input("Enter States Sequence separated by space: ").split(" ")




        