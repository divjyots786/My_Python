import pandas as pd
#SeriesMethod only used for 1D Array
# marks = pd.Series([90,80,75,95])
# print(marks)

# marks = pd.Series(
#     [90,80,75],
#     index=["Rahul","Aman","Simran"]
# )
# print(marks)

# data={
#     "Math":90,
#     "Science":80,
#     "English":95
# }
# marks = pd.Series(data)
# print(marks)



# s = pd.Series([10,20,30,40,50])
# v= pd.Series([10,20,30])
# # print(s[1:4])
# # print(s+10)
# s[2]=900
# print(s)
# print(s*2)
# print(s**2)
# print(s>15)
# print(s[s>15]) #Filteratings
# print(len(s)) #Length of series
# print(s.values)# vaules of series
# print(v.index)#Index of series
# print(v.mean())
# print(v.median())
# print(v.sum())
# print(v.min())
# print(v.max)








#              DATA FRAME USED FOR 2D ARRAY

# data = {
#     "Name":["Amit","Rubina","Asees"],
#     "Age":[34,56,23],
#     "City":["Delhi","Panipat","Jalandhar"]

# }
# df=pd.DataFrame(data)
# print(df)

# data=[
# {"Name":"Amit","Age":22},
# {"Name":"Rahul","Age":89}
# ]

# df=pd.DataFrame(data)
# print(df)

df=pd.DataFrame({
"Name":["A","B","C"],
"Age":   [20,30,40]
})
print(df.shape)
print(df.columns)
print(df.index)
print(df.dtypes)
print(df.info)



data = [
    {"Name":"Rahul","Gender":"MAle","Age":21},
    {"Name":"Asees","Gender": "Female","Age":19}

]
df= pd.DataFrame(data)
print(df)

print(df.iloc[0]) # Iloc used for accessing rows
print(df.iloc[0:2])