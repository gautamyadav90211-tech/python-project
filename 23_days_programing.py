# string function
# common fubction
# 1 len
c = "kolkata"
len(c)
# 2 max
max(c)
# 3 min
min(c)
# 4 sorted
sorted(c,reverse=True)

# capatitalize title upper lower swapcase
c
c.capitalize()
"it sitting now".capitalize()
# title
"it sitting now".title()
# upper all world ko up me la jata hai and lower nachi lata hai
"kolKATA".swapcase()


# count function
"it is ranning".count("i")

# find
"it is ranning".find("i")
"it is ranning".count("is")
# index
"it is ranning".index("rain")
# endswith
"it is ranning".endswith("ing")
"it is ranning".endswith("it")
# stratwith
"it is ranning".startwith("it")
# format
"hello may name is{} and i am {}".format("NISLE",21)
"hello may name is{NAME} and i am {AGE}".format( NAME = "NISLE",AGE = 21)



# isalnum /isalpha/isdecimal/isdigit/isidentifier
"flat20".isalnum()
"flat20".isalpha()
"20".isdigit()
"hello world".isidentifier()

# split
"who is the prime minister of india".split()


# join function
"who is the prime minister of india".join()

# replace
"hii my name is ankit".replace("my","i")

# strip
name = "             gautam   "
name.strip()

