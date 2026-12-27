#  sets
# sets do not allow duplicates
# sets have no indexing
# sets dont allow mutable data types
# sets itself is a mutable datatype

# create a set
S1 = {}
S1
{}
type(S1) 
S1 = set()
S1
S2 = {"HELLO",45,True}
S2
S3 = {1,2,1,1,3,34,}
S3
S4 = {(1.2.3,"hello")}

# # access item no indexing work
# S1 = (1,2,3,4) no work
# add 
S = {10, 20, 30, 40}

S.add(50)

print(S)
{10, 20, 30, 40, 50}
# delete
# remove
S = {10, 20, 30, 40, 50}

S.remove(30)

print(S)
{10, 20, 40, 50}
# discart
S = {10, 20, 30, 40, 50}

S.discard(30)

print(S)
{10, 20, 40, 50}
# clear
S = {10, 20, 30, 40, 50}

S.clear()

print(S)
set()
# del
S = {10, 20, 30, 40, 50}

del S

print(S)
NameError: name 'S' is not defined
# operation addition and multiplicationnot work and all work

