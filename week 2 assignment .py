#empty list
my_list = [ ]

#adding items to list using Append method
my_list.append  (10)
my_list.append (20)
my_list.append (30)
my_list.append (40)

#Inserting the value of 15 at the second position
my_list.insert (2,15)

#Extending the list
my_list.extend ([50,60,70])

#Removing last element from list
del my_list [-1]

#Sorting my_list in an ascending order
my_list.sort()

#Find and print value of 30 in my_list
if 30 in my_list:
      index= my_list.index (30)
      print(f"30 found at index {index}")