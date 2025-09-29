# Blythe Waters, 09/28/2025, Assignment 7
'''
Assignment 7 - Extracting Emails and URLs from a Memory Dump
This script reads a memory dump file (memdump.bin) in 1MB chunks,
extracts emails and URLs using regular expressions, counts occurrences,
and displays the results in sorted PrettyTables.
'''
import re
from prettytable import PrettyTable

FILE_PATH = 'dumps/memdump.bin'  # path to the memory dump
CHUNK_SIZE = 1024 * 1024         # 1MB chunks


# Enhanced email regex to support multi-part domains and longer TLDs
email_pattern = re.compile(
    rb'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}(?:\.[A-Za-z]{2,})?\b'
)

# Enhanced URL regex to support subdomains, paths, tilde, query strings
url_pattern = re.compile(
    rb'\b(?:http|https|ftp)://[\w.-]+(?:\.[\w.-]+)+(?:[\w\-\._~:/?#[\]@!$&\'()*+,;=]*)'
)

email_counts = {}
url_counts = {}

# Read the file in chunks and extract emails and URLs
try:
    with open(FILE_PATH, 'rb') as f:
        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break

            emails = email_pattern.findall(chunk)
            for e in emails:
                e_clean = e.lower().rstrip(b'.')  # remove trailing dot if present
                email_counts[e_clean] = email_counts.get(e_clean, 0) + 1

            urls = url_pattern.findall(chunk)
            for u in urls:
                u_clean = u.rstrip(b'.')
                url_counts[u_clean] = url_counts.get(u_clean, 0) + 1

except FileNotFoundError:
    print(f"Memory dump file not found: {FILE_PATH}")
    exit()
except Exception as err:
    print(f"Error processing file: {err}")
    exit()

# Format Results

def display_table(count_dict, title):
    """Display a PrettyTable sorted by frequency and alphabetically."""
    table = PrettyTable(['Occurrences', 'Item'])
    for key, value in count_dict.items():
        table.add_row([value, key.decode('utf-8', 'ignore')])
    table.align = 'l'
    print(f"\n{title} - Sorted by Occurrence")
    print(table.get_string(sortby='Occurrences', reversesort=True))
    
    print(f"\n{title} - Sorted Alphabetically")
    print(table.get_string(sortby='Item'))

display_table(email_counts, 'Emails')

display_table(url_counts, 'URLs')

print("\nScript End")

# === Extra Credit Notes ===
'''
6) Email regex limitations:
- Trailing characters immediately after an email (like mark@facebook.comaudio) can be included
because memory dumps often lack clear separators after emails.
- Rare or unusual symbols in emails might not be captured.
- Multi-part domains like .co.uk are mostly supported, but very rare TLDs could be missed.s
8) URL regex limitations:
- Only URLs with a scheme (http, https, ftp) are matched.
- Trailing punctuation attached to a URL may be captured.
- Some unusual URL encodings or missing schemes (like www.example.com) are not matched.
- Subdomains and paths are mostly captured, but extremely complex URLs might fail.
'''
# === Assignment Edits Completed ===

'''
Assignment #7 - Extracting Emails and URLs from a Memory Dump

Please add your name, date, assignment number to the top of this script

=== TASK ===

A memory dump is a raw copy of all (or nearly all) the contents of a computer’s RAM at a given time. 
An example of this is the mem.raw file in D2L. (It's too big for GitHub)

To make sense of these dumps, investigators use different tools to read them.
Among those tools, they can use Access Data's FTK Imager - A forensic imaging and preview tool used in digital forensics.

For this assignment,
A tiny scrubbed section of a memory dump extracted by FTK Imager (memdump.bin) has been provided for you in the dumps folder.
Your goal is to review this file dumps and extract all email addresses and urls from the file using Python regular expressions to aid in the forensic investigation.

To do this, please write a Python script that does the following:

1) Use regular expressions to extract and report all the e-mail and urls found in the memorydumps.
2) Count occurrences of each unique item.
3) Display the results in sorted tables by frequency and alphabetically using PrettyTable.
4) Process the file in 1MB chunks to simulate handling large data.

=== REGULAR EXPRESSIONS STARTING POINT === 

These are patterns you can use as a starting point.

Email Pattern:

ePatt = re.compile(b'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4}') 

The email pattern shared above will work for:
admin@google.com
admin@google.com. <-- with trailing "." (Not Valid)

but not for:
admin@google.co.uk
admin@germany.travel

5) Enhance this regular expressions to fix the issues described above.
6) Describe in the comments any additional limitations you found in the RegEx
      For 1 Point of Extra Credit - Address the limitations.


Url Pattern:

uPatt = re.compile(b'\w+:\/\/[\w@][\w.:@]+\/?[\w.\.?=%&amp;=\-@$,]*')

The url pattern shared above will work for:
http://example.com
http://1.2.3.4/test
http://@@@//// <-- (Not Valid)
http://foo.com??a=1 <-- (Not Valid)

but not for:
http://sub-domain.example.com
http://example.com/~user/

7) Enhance this regular expressions to fix the issues described above.
8) Describe in the comments any additional limitations you found in the RegEx
      For 1 Point of Extra Credit - Address the limitations.

=== Submit ===

1) Your Python script (This File Edited)
2) Screenshot of your results in the "docs" folder
3) Link to your repository in D2L

=== Examples ===
Use the examples to help guide you for this assignment.

'''
