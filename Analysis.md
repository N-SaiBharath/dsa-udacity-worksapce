## Task0

**Description**: The problem require printing 1. First record from texts.csv and 2. Last record from calls.csv

**Approach**: Opened texts.csv, read all records into a list, printed the first element using index "0", similarly after reading all the records of calls.csv into a list, printed the last element using index "-1".

**Complexity Analysis**:
- **Algorithm**: reader reads the entire csv file and convets to list(reader) and accesing using indexes.
- **Big O Notation**: O(T) where T is number of records in texts.csv,
O(C) where C is number of records in calls.csv,
O(1) - access first and last elements,
Time Complexity - O(T+C)
- **Justification**: Each csv file is read entirely to access the first and last element. reading each file takes linear time proportional to its size.

## Task1

**Description**: To print total number of different phone numbers in texts.csv and calls.csv

**Approach**: Read all the records and store it in texts and calls, then proceeded with iterating through the rows with phone numbers and stored in a set(cause it only stores unique values)

**Complexity Analysis**:
- **Algorithm**: reader reads all the records and with for loop indexing stored all the unique values into a set
- **Big O Notation**: O(T) where T is number of records in texts.csv,
O(C) where C is number of records in calls.csv,
O(1) - inserting each element into a set,
Time Complexity - O(T+C)
- **Justification**: Each csv file is read entirely to access the phone numbers. reading each file takes linear time proportional to its size.

## Task2

**Description**: To find the telephone number with most duration on phone

**Approach**: Read all the records of calls.csv and store the caller, receiver and duration through indexing and store the numbers with their duration in dictionary and add the duration to it. Loop the entire dictionary to get the number with max_duration value.

**Complexity Analysis**:
- **Algorithm**: reader reads all the records and with for loop stores the call durations in a dictionary and another for loop o find the max duration.
- **Big O Notation**: O(C) where C is number of records in calls.csv,
O(N) - Number of unique numbers
Time Complexity - O(C)
- **Justification**: Calls csv file is read entirely to access the phone numbers and duration. reading the file takes linear time proportional to its size and with loop storing the unique numbers in a dictionary and their duration values it is also proportional to the length of unique numbers. Since the total records will always be greater than unique_numbers, hence time complexity O(C)

## Task3

**Description**: To find the area codes and mobile prefixes called by people in bangalore. Also to find the percentage of calls made from bangalore to bangalore

**Approach**: Read all the records of calls.csv and Get the numbers with indexing. Using conditional statements store the mobile prefixes that made calls with bangalore area code. ALso at the same time find the total number of calls made to bangalore codes.

**Complexity Analysis**:
- **Algorithm**: reader reads the records in calls.csv, then stores the caller and receiver numbers and with main condtion as caller number start with (080) proceed with matching records and storing the receivers numbers and storing the same area code calls in a variable to calculate percentage
- **Big O Notation**: O(C) where C is number of records in calls.csv,
O(K log K) where K is number of unique codes, very small
O(1) set insertions
Time Complexity - O(C)
- **Justification**: The record reader has the most iterations as the total iteartions are always linear with number of records. while set insertions are O(1) and storing unique codes with if else conditions will not add much complexity compared to the recor reader

## Task4

**Description**: To find the callers with only outggoing and doesn't receive phone calls and texts.

**Approach**: Read all the records of calls.csv and texts.csv. Get the numbers with indexing. Create 4 sets to store all the records distinctly and subtract the valid numbers with telecaller kind of numbers

**Complexity Analysis**:
- **Algorithm**: reader reads the records in calls.csv and texts.csv, then stores the caller and receiver numbers into sets using for loops. Then subract the call receivers, text senders and receivers from main set callers which will give us telecallers.
- **Big O Notation**: O(C) where C is number of records in calls.csv,
O(T) where T is number of records in texts.csv,
O(N) - set subtraction
Time Complexity - O(C + T)
- **Justification**: The record reader has the most iterations as the total iteartions are always linear with number of records. while set insertions are O(N).


