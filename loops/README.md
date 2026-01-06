# Part 1: For Loop Exercise: Student Names

## Objective
In this exercise, you will practice working with lists, loops, conditional statements, and string interpolation in Python.

## Instructions

1. Create a variable named `students` and initialize it as an empty list.

2. Add the names of as many classmates as you know to the `students` list.

3. Write logic to iterate through the `students` list and print each student's name on its own line.

4. Modify your logic so that a student's name is printed **only if** it contains five (5) or more characters.

5. While iterating through the list, keep a count of how many students have names with five (5) or more characters.

6. After processing all students, print:
   - The number of students with long names (five or more characters)
   - The total number of student names in the list

7. Use string interpolation to format and display both counts in a clear, readable message.

---

## Double Check Your Work

[For Loop Validation](https://pythontutor.com/visualize.html#code=correctly_spelled_names%20%3D%20%5B%22Rashawn%22,%20%22Bruno%22,%20%22Taishawn%22,%20%22Laniyah%22,%20%22Jahriah%22,%20%22Amya%22,%20%22Takima%22,%20%22Joel%22,%20%22Jeremy%22,%20%22Stacey%22,%20%22Jaico%22,%20%22Deyjah%22,%20%22Juliamay%22,%20%22Hao%20Kyle%22,%20%22Xiaohui%22,%20%22Demilade%22,%20%22Jade%22,%20%22Cordell%22,%20%22Charlize%22,%20%22Marlon%22,%20%22Carson%22,%20%22Larayon%22,%20%22Isabella%22,%20%22Benjamin%22%5D%0A%0Astudents%20%3D%20%5B%5D%20%23%20paste%20your%20list%20here%0A%0Anum_long_names%20%3D%200%0Anum_names_spelled_correct%20%3D%200%0A%0Afor%20student%20in%20students%3A%0A%20%20%20%20if%20len%28student%29%20%3E%3D%205%3A%0A%20%20%20%20%20%20%20%20num_long_names%20%2B%3D%201%0A%20%20%20%20%20%20%20%20print%28student%29%0A%20%20%20%20%20%20%20%20%0A%20%20%20%20if%20student%20in%20correctly_spelled_names%3A%0A%20%20%20%20%20%20%20%20num_names_spelled_correct%20%2B%3D%201%0A%20%20%20%20%20%20%20%20%0Aprint%28f%22%7Bnum_long_names%7D%20students%20have%20names%20with%205%20or%20more%20letters%22%29%0Aprint%28f%22I%20remembered%20%7Blen%28students%29%7D%20names%22%29%0Aprint%28f%22I%20spelled%20%7Bnum_names_spelled_correct%7D%20names%20correctly%22%29&cumulative=false&heapPrimitives=nevernest&mode=edit&origin=opt-frontend.js&py=311&rawInputLstJSON=%5B%5D&textReferences=false)


# Part 2: While Loop Exercise: School Progression

## Objective
In this exercise, you will practice using variables, `while` loops, conditional statements, and control flow in Python. You will model a student's progression through school using code.


## Instructions

### Part 1: Setting Up the Loop
1. Create a variable named `grade` and initialize it to `0`.

2. Write a `while` loop that runs as long as `grade` is less than `13`.
   - Inside the loop, print the message:  
     **"I'm in school"**

3. Run your program.
   - Does the program run forever?
   - Write a comment in your code explaining **why or why not**.

---

### Part 2: Fixing the Infinite Loop
4. Update your loop so that `grade` increases by `1` during each iteration.
   - This represents advancing one grade level each year.

5. After the `while` loop finishes running, print the message:  
   **"I graduated"**

---

### Part 3: Adding School Levels
6. Update the `while` loop to print a more specific message based on the value of `grade`:
   - If `grade` is less than or equal to `5`, print:  
     **"I'm in elementary school"**
   - If `grade` is less than or equal to `8`, print:  
     **"I'm in middle school"**
   - If `grade` is less than or equal to `12`, print:  
     **"I'm in high school"**

---

### Part 4: Exiting the Loop Early
7. Consider this question:
   - What if a student needs to leave school early?
   - Research the Python keyword that allows you to exit a loop immediately.
   - Update your program to demonstrate how this works.

---

### Part 5: Graduation Check
8. Update the final **"I graduated"** message so that it only prints if the student actually reaches graduation.
   - Hint: You may need to use a conditional statement or an additional variable.

---

### Part 6: Challenge Question
9. **Advanced Challenge**  
   - Suppose the student is exceptionally advanced and skips a grade (for example, skipping 6th grade at age 10).
   - Update your program to show how `grade` can increase by more than `1` during a single loop iteration.

---

## Submission Requirements
- Your code must run without errors.
- Include comments explaining your logic.
- Be prepared to explain how your loop works.

Good luck, and happy coding!
