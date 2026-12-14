hours=[1,2,3,9,10, 11,12]
centres=[hours[0],hours[1]]
for round_number in range(1,5):
    groups=[[],[]]
    for val in hours:
        first=abs(val-centres[0])
        second=abs(val-centres[1])
        groups[0 if first<=second else 1].append(val)
    centres=[round(sum(group)/len(group),1) for group in groups]
    print("Round",round_number,groups,"centres",centres)