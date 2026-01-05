import sqlite3
from pathlib import Path


DB_PATH = Path("student_grades.sqlite")


def _initialize_db():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS student_grades (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                subject TEXT NOT NULL,
                exam_name TEXT NOT NULL,
                grade REAL NOT NULL,
                summary TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()


def register_student_grades(
    student_name: str,
    student_grade: str,
    subject: str,
    exam_code: str,
    exam_title: str,
    total_questions: int,
    correct_answers: int,
    wrong_answers: int,
    final_grade: float,
    teacher_notes: str = ""
) -> str:
    """
    Persist a student's exam result in a normalized format.
    """

    _initialize_db()

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO student_grades (
                student_name,
                student_grade,
                subject,
                exam_code,
                exam_title,
                total_questions,
                correct_answers,
                wrong_answers,
                final_grade,
                teacher_notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            student_name,
            student_grade,
            subject,
            exam_code,
            exam_title,
            total_questions,
            correct_answers,
            wrong_answers,
            final_grade,
            teacher_notes
        ))
        conn.commit()

    return (
        f"Grade recorded for {student_name} "
        f"({student_grade}) - {subject}."
    )
