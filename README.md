# 🎓 Student Management System

A menu-driven command-line application in Python for managing student records, marks and grades. Data is stored in a plain text file, so no database or third-party library is needed.

## ✨ Features

- Add students, with duplicate roll numbers rejected
- View all records with total, percentage and grade
- Search, update and delete records by roll number
- Save data to `students.txt` and load it automatically at startup
- Auto-save on exit

## 🛠️ Tech Stack

- **Language:** Python 3
- **Storage:** Comma-separated text file
- **Dependencies:** None

## 🚀 Getting Started

```bash
git clone https://github.com/borseharshal685-eng/STUDENT-MANAGEMENT-SYSTEM-.git
cd STUDENT-MANAGEMENT-SYSTEM-
python "STUDENT MANAGEMENT SYSTEM.py"
```

Run the command from the project folder so the program can find `students.txt`.

## 📋 Menu

```
========= STUDENT MANAGEMENT SYSTEM =========
1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Save Data
7. Exit
```

## 📊 Grading

Each student has marks in Math, Science, English, Hindi and Social Studies (out of 100 each).

| Percentage | Grade |
|------------|-------|
| 90 and above | A+ |
| 80 to below 90 | A |
| 70 to below 80 | B |
| 60 to below 70 | C |
| 50 to below 60 | D |
| Below 50 | F |

## 💾 Data Format

One student per line in `students.txt`:

```
Standard,Name,Roll,Age,Math,Science,English,Hindi,SocialStudies
```

## ⚠️ Known Limitations

- Entering non-numeric marks stops the program, and unsaved changes are lost
- Marks are not checked to be between 0 and 100
- Commas in text fields are not supported; such records are skipped on the next load

## 🔮 Future Improvements

- Input validation
- Use the `csv` module for safer storage
- Database support (SQLite)
- Graphical interface

## 📑 Presentation

[Project presentation (PPTX)](Student-Management-System-Modernizing-Academic-Administration.pptx)

## 👤 Author

**Harshal Borse**
[GitHub](https://github.com/borseharshal685-eng) · [LinkedIn](https://linkedin.com/in/harshal-borse1809)
