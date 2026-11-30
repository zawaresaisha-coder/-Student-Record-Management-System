# Testing Report

Run the application using `python src/main.py` from the project root.

| Test | Input / Action | Expected result |
|---|---|---|
| Add valid student | Unique roll number, valid marks and attendance | Student added and saved |
| Duplicate roll number | Add same roll number twice | Duplicate error |
| Invalid marks | Enter marks above 100 | Input rejected |
| Invalid attendance | Enter attendance below 0 or above 100 | Input rejected |
| Search existing | Existing roll number | Student report displayed |
| Search missing | Unknown roll number | Not found message |
| Update existing | Existing roll number and new values | Record updated |
| Delete existing | Existing roll number | Record deleted |
| Invalid menu | Choice such as 9 | Invalid menu message |
| Persistence | Add record, exit, restart | Record still available |

## Manual test evidence
Take screenshots of:
1. Main menu
2. Adding a student
3. Displaying all students
4. Searching and generating a report
5. JSON file containing saved data
6. GitHub repository after upload
