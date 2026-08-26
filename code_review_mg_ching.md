Annex C
Name: Amira P Ching
Section: Magnesium
Date: 08-26-2026



**Instructions:**

**The problem: Search for a Number in a Sorted List**

**For example: Both algorithms could search:**   
numbers = [5, 12, 18, 23, 31, 47, 56, 68, 74, 90]  
target = 47

| Implementation 1 |
```
{
def linear_search(numbers, target):
   for i in range(len(numbers)):
       if numbers[i] == target:
           return i

   return -1
}
```

| Implementation 2 |
```
{
def binary_search(numbers, target):
   low = 0l
   high = len(numbers) - 1


   while low <= high:
       middle = (low + high) // 2


       if numbers[middle] == target:
           return middle
       elif numbers[middle] < target:
           low = middle + 1
       else:
           high = middle - 1

   return -1
}
```



**1. Efficiency**

Which algorithm is faster when the list of numbers is very large? Why?

Theoretically binary search would be faster if and only if the list was organized and listed from lowest to highest. But in an unorganized list linear search is better because it won't provide inaccurate results. Linear uses a system wherein it individually checks every variable until it finds a match. Binary uses a system wherein it checks for the middle value and compares it to the target and eliminates the higher part if the target is lower than the middle value and vice- versa. In a large organized list binary search is better but if it's an unorganized list of any size the for loop is better. 

**Checklist to guide your answer:**
[ ]How many elements might the algorithm need to check?
[ ]Does the algorithm reduce the search area as it runs?
[ ]Does the algorithm still work efficiently with a very large list? 



**2. Readability**

Which algorithm is easier to understand at first glance? What makes it clearer?

Linear search is easier to understand because all its doing is going down the list and matching each number to the target according to where it is on the list but binary search uses a complicated method  which labels some specific variables based on position within the list and it doesn't work on unsorted list because it finds the number in the middle and compares if it is higher or lower. If the middle number is lower than the target it completely gets rid of the lower part of the list and If the middle number is not lower than the target it completely gets rid of the higher part.

**Checklist to guide your answer:**
[ ]How meaningful are the variable names?
[ ]How simple is the logic?
[ ]How concise is the code? 
[ ]How easy is it to follow the search process? 



### **3. Maintainability**

If you had to modify the program, such as changing what happens when the target is found, which algorithm would be easier to update? Why?

Linear Search is easier to maintain and modify. Because its structure is simple and relies on a single loop and condition, changing the outcome or adding functionality has a lower risk of introducing bugs and providing errors. Updating Binary Search needs loop conditions and index calculations. Small modifications can create errors or infinite loops.

**Checklist to guide your answer:**
[ ]Is the structure straightforward?
[ ]Would adding new steps break the code easily? 
[ ]Is there less chance of errors when updating? 



### **4. Testability**

Which algorithm is easier to test with different inputs? Why?

Both algorithms are relatively easy to test with different inputs but the main factor we need to consider is what type of list. If the list is unorganized or contains strings, linear search is better but an organized list is better to use with binary search. Linear search is easier to test because it makes lesser assumptions and less conditions whereas the while loop needs more test of the use cases and more attention to the conditions.

**Checklist to guide your answer:**
[ ]Can you test with small lists easily?
[ ]Does the algorithm have fewer conditions to check? 
[ ]Is the output predictable and clear? 
[ ]Can you test with small lists easily? 
[ ]Does the algorithm have fewer conditions to check? 
[ ]Is the output predictable and clear? 



### **5. Reliability and Input Validation**

What should the algorithm check to avoid errors when receiving input from a user?

The binary search should ensure that it has run a sorting algorithm such as numbers.sort() but the linear algorithm is highly unlikely to crash because it handles both strings and variables. Linear search, however, is less reliable if there is a large amount of variables such as 1million variables.

**Checklist to guide your answer:**
[ ]Does the algorithm check if the list is empty? 
[ ]Does it handle invalid inputs (like letters instead of numbers)? 
[ ]Does it avoid crashing when inputs are unusual? 
[ ]Does it check that the list is sorted before using Linear Search? 



### **6. Final Answer**

Based on your answers from 1 to 5, Which algorithm would you choose for this problem, and under what conditions would the other algorithm be more suitable? Summarize your answer.

Linear search for unorganized lists or lists that include strings. Binary search for large amounts of organized data or you could run a sorting algorithm such as numbers.sort()