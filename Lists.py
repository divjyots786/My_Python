#Extra class Shanivaar aali

#             LISTS [multiple data types in one variable] {in square bracketts only "[]"}
#1) Lists are mutuable (string value or any other data type can be changed)
#2)hetrogeneous(saare data types add hoskde ;no issues)
#3)ordered hundi aa
#4)indexing use ho jandi hai ehde ch

l1 = ["Ravit","2.0","5", 10 ,True] 

l2 = [1,"a",2,"c",3,"b",4,"d","e",10,"z",11,"t","i"]
# print(l1[1])


# print(l1[0] + l2[2])
# print(l1[2:])

# l1[3] = 12

# print(l1[3])
l1[1:4]="orange"
print(l1)

#methods to add an element in the variable
# 1)append (value nu last ch add krdinda)
# 2)insert (inbetween elements add hojange)
# 3)extend (two lists nu add krna)

# l1.append(5.6)
# print(l1)

# l1.insert(2,"orange")
# print(l1)


# a = ["apple","banana","cherry"]
# b =[1,2,3,4]


# a.extend(b)
# print(a)

# b.extend(a)
# print(b)
#                              METHODS TO REMOVE VALUE/ELEMENTS FROM A LIST
#         REMOVE ELEMENT  (directly remove ho janda)     &           POP Element {indexing value (+ indexing }dinde aa to remove )




# l1.remove("Ravit")
# print(l1)


# l1.pop(2)
# print(l1)

#                             SORT FUNCTION DOESNOT SUPPORT DATA TYPES MORE THAN 1
#         WHICH MEANS ONLY ONE FUNCTION AT A TIME CAN BE 


# l1.sort()
# print(l1)

# l2.sort() 
# print(l2)
# l3=[10,50,30,90,1,7] # normal ascending order is obtained
# l3.sort()


# l3.sort(reverse="True") # descending order
# print(l3)

# l3.clear()  #clear krdena sare elements 
# print(l3)

#                                                          COPY METHOD


a= ["apple","banana","cherry","mango", "apple", "banana"]
# x = a.copy()
# print(x)

# x= a.count("apple")
# print(x)


# x= a.reverse() # inbuilt method to reverse the elements present in the strings
# print(a)

