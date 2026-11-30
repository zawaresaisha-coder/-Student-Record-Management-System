# Flowcharts

The following Mermaid flowcharts can be viewed in VS Code with a Mermaid preview extension or on GitHub.

## Add Student
```mermaid
flowchart TD
    A([Start]) --> B[/Enter student details/]
    B --> C{Roll number exists?}
    C -- Yes --> D[Show duplicate error]
    C -- No --> E{Marks and attendance valid?}
    E -- No --> F[Show validation error]
    E -- Yes --> G[Add student to list]
    G --> H[Save JSON file]
    H --> I[Show success]
    D --> J([End])
    F --> J
    I --> J
```

## Search Student
```mermaid
flowchart TD
    A([Start]) --> B[/Enter roll number/]
    B --> C[Search student list]
    C --> D{Record found?}
    D -- Yes --> E[Display student report]
    D -- No --> F[Display not found]
    E --> G([End])
    F --> G
```

## Save Data
```mermaid
flowchart TD
    A([Start]) --> B[Open students.json in write mode]
    B --> C[Convert student list to JSON]
    C --> D[Write data to file]
    D --> E[Close file]
    E --> F([End])
```

## Load Data
```mermaid
flowchart TD
    A([Start]) --> B{Data file exists?}
    B -- No --> C[Create empty JSON list]
    B -- Yes --> D[Open and read JSON file]
    C --> E[Return student list]
    D --> E
    E --> F([End])
```
