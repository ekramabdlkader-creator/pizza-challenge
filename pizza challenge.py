bill=0
size= input("ente pizza size? (S,M,L)")
if  size=="S":
    bill=15
elif size=="M":
    bill=20
elif size=="L":
    bill=25
else :
    print("invalid pizza choice")
add_cheese=input("do you want extra pizza?(Y,N)")

if add_cheese=="Y":
    bill=bill+2
    print(f"ypur final bill is ,{bill}")

