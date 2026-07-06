# 1.
# outer for loop
for row in range(5):
    # inner for loop
    for col in range(5):
        # condition
        if (row+col)%2==0:
            # print condition
            print("*", end=" ")
        else:
            print(".", end=" ")
    print()