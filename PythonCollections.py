from collections import Counter
#count elements in a list
colors = ["red","Blue","red","green","blue","red"]
color_count = Counter(colors)
print(color_count)

#Count characters in a strings
char_count = Counter("mississippi")
print(char_count)

#Most Common elements

print(char_count.most_common(2))

#Arithmetic with Counters

c1 = Counter(a=3,b=5)
c2 =Counter(a=5,b=5)
print(c1+c2)
print(c1-c2)


#defaultdict
from collections import defaultdict
# Default value of int(0)
word_count = defaultdict(int)
for word in "the cat sat on the mat".split():
    word_count[word]+=1










#namedtuple

from collections import namedtuple

#Define a named tuple

Point = namedtuple('Point',['x','y'])
Color=namedtuple('Color','red green blue')
