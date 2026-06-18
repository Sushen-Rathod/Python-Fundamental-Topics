# dictionary
#
# info = {
#     'name':'Rahul',
#     'age':18,
#     'school':'city school',
#     'subjects':('maths','physics'),
#     'games':('football','badminton','cricket','basketball'),
# }
# print(info)
# print(info['name'])
# print(info['age'])

#nesting
# students = {
#     'name':'Rahul',
#     'age':18,
#     'subjects':{
#         'maths':90,
#         'physics':80,
#         'chemistry':70,
#     },
#     'games': ('football', 'badminton', 'cricket', 'basketball'),
#
# }
# #print(students['subjects']['maths'])
#
# print(students.items())



#Sets

# set={1,2,"boat","cat",25.6,78.34,'True','False',}
# print(type(set))
# set.add("dog")
# print(set)
# set.remove("dog")
# print(set)
# set.pop()
# print(set)
# set.pop()
# print(set)
#
# set1 = {1,3,4,5,'a','b','d','f',6,7,8,9}
# set2 = {1,2,3,4,5,6,7,8,9}
# print(set1.intersection(set2))
# print(set1.union(set2))
# print(set1.difference(set2))


# dict = {
#     'table':('a piece of furniture','list of fact and figures'),
#     'cat':'a small animal',
#     }
# print(dict['cat'])
#

i = {}
a = float(input('enter marks of physics:'))
b = float(input('enter marks of maths:'))
c = float(input('enter marks of chemistry:'))
i.update({'maths':a,'physics':b,'chemistry':c})
print(i)








