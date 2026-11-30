# Algorithms and Pseudocode

## 1. Add Student
Algorithm:
1. Accept roll number, name, three marks and attendance.
2. Check whether roll number already exists.
3. Validate marks and attendance are between 0 and 100.
4. Create a student record.
5. Add the record to the student list.
6. Save the list to the JSON file.

Pseudocode:
```
START
INPUT roll_number, name
INPUT three subject marks
INPUT attendance
IF roll_number already exists
    DISPLAY duplicate error
ELSE IF any mark or attendance is outside 0 to 100
    DISPLAY validation error
ELSE
    CREATE student record
    ADD record to students
    SAVE students
    DISPLAY success
END IF
STOP
```

## 2. Search Student
Algorithm:
1. Accept roll number.
2. Check each student record.
3. If roll number matches, display report.
4. Otherwise display not found.

Pseudocode:
```
START
INPUT roll_number
FOR each student
    IF student.roll_number equals roll_number
        DISPLAY student report
        STOP SEARCH
    END IF
END FOR
DISPLAY "Student record not found"
STOP
```

## 3. Update Student
Algorithm:
1. Accept roll number.
2. Find the student.
3. Ask which details should change.
4. Validate new values.
5. Update the record and save.

## 4. Delete Student
Algorithm:
1. Accept roll number.
2. Find matching record.
3. If found, remove it and save.
4. Otherwise display not found.

## 5. Calculate Average and Grade
Pseudocode:
```
average = SUM(marks) / LENGTH(marks)
IF average >= 90: grade = A+
ELSE IF average >= 80: grade = A
ELSE IF average >= 70: grade = B
ELSE IF average >= 60: grade = C
ELSE IF average >= 50: grade = D
ELSE: grade = F
```

## 6. Save and Load
Save: open JSON file in write mode, convert student list to JSON, and write it.
Load: open JSON file in read mode, parse JSON, and return the student list.
