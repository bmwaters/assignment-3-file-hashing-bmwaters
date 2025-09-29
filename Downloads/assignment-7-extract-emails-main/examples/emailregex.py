'''
Using Regular Expressions to Find e-mails

'''

import sys
import re
from binascii import hexlify 
from prettytable import PrettyTable

# File Chunk Size
CHUNK_SIZE =  4096

# regular expressions

ePatt = re.compile(b'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4}')  

# Create empty lists
emailDict = {}

# Read in the binary file test.bin
with open('mem.raw', 'rb') as binaryFile:
    while True:
        chunk = binaryFile.read(CHUNK_SIZE)
        if chunk:
            emails = ePatt.findall(chunk)
            
            for eachEmail in emails:
                eachEmail = eachEmail.lower()
                try:
                    value = emailDict[eachEmail]
                    value += 1
                    emailDict[eachEmail] = value
                except:
                    emailDict[eachEmail] = 1
        else:
            break
        
emailTable = PrettyTable(['Occurrences','E-Mail Address'])

for key, value in emailDict.items():
    emailTable.add_row([value, key.decode("ascii", "ignore")])
    
print("EMAILS: Sorted by occurrence")
emailTable.align = "l" 
print(emailTable.get_string(sortby="Occurrences", reversesort=True))
print("\n\n")

