user = "how are you?"
print(user.split())

L = []
for i in user.split():
    print(i.capitalize)
    L.append(i.capitalize())
    print(L)
    print(" ".join(L))

    # 
    sample = 'abc@gmail.com'
    print(sample[:sample.find("a")])


    #
L1 = [1,2,2,2,4,5,3,3]
L2 = [3,4,3]
L = []
for i in L1:
    if i is not L1:
        L.append(i)
        print(L)