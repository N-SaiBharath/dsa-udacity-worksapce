"""
Read file into texts and calls.
It's ok if you don't understand how to read files.
"""
import csv
with open('texts.csv', 'r') as f:
    reader = csv.reader(f)
    texts = list(reader)

with open('calls.csv', 'r') as f:
    reader = csv.reader(f)
    calls = list(reader)

diff_numbers = set()

for row in texts:
    diff_numbers.add(row[0])
    diff_numbers.add(row[1])

for row in calls:
    diff_numbers.add(row[0])
    diff_numbers.add(row[1])

print(f"There are {len(diff_numbers)} different telephone numbers in the records.")
"""
TASK 1:
How many different telephone numbers are there in the records? 
Print a message:
"There are <count> different telephone numbers in the records."
"""
