# Clintonel Student Grade Calculator

A simple command-line Python program from Clintonel Innovation Center that calculates a student's total score, average score, and grade for English, Mathematics, and Computer Science.

## Features

- Accepts the student's name.
- Accepts scores for three subjects.
- Calculates the total and average scores.
- Assigns a grade using the configured grading scale.
- Displays a personalized performance message.

## Requirements

- Python 3.8 or later

The program uses only Python's standard library, so no additional packages are required.

## Running the Program

1. Open a terminal in the project directory.
2. Run:

   ```bash
   python CIC_Grader.py
   ```

   On some systems, use `python3` instead:

   ```bash
   python3 CIC_Grader.py
   ```

3. Enter the requested student name and scores when prompted.

## Grading Scale

The grade is based on the average of the three subject scores:

| Average score | Grade |
| --- | --- |
| 70-100 | A |
| 60-69.99 | B |
| 50-59.99 | C |
| 45-49.99 | D |
| 40-44.99 | E |
| 0-39.99 | F |

## Example

```text
Enter Student Name: Ada Lovelace
Enter English Score: 80
Enter Mathematics Score: 75
Enter Computer Science Score: 85

Student Name: Ada Lovelace
Total Score: 240.0
Average Score: 80.00
Grade: A
```

## Project Structure

```text
CPN/
├── CIC_Grader.py
└── README.md
```

## Notes

- Scores must be entered as numbers, including decimals when needed.
- The current program reports `Invalid` when the calculated average is below 0 or above 100.
- Non-numeric input raises a Python `ValueError`; input validation is not currently implemented.