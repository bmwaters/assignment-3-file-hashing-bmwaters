'''
Removal of special characters

'''

# Python Standard Library
import re   # Regular Expressions

s = "This is %% $#.. ,? test,, !! ~~ .."
txt = re.sub('[^A-Za-z]', ' ', s)

print(s)
print(txt)

wordsComplex = s.split()
wordsSimple = txt.split()

print(wordsComplex)
print(wordsSimple)
