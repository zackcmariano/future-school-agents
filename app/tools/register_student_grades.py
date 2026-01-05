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
    student_id: str,
    subject: str,
    exam_name: str,
    grade: float,
    summary: str = ""
) -> str:
    """
    Persist a student's grade into the academic database.

    Args:
        student_id (str): Student identifier
        subject (str): Subject name
        exam_name (str): Exam name or code
        grade (float): Final numeric grade
        summary (str): Summary of correct and incorrect answers

    Returns:
        str: Confirmation message
    """

    _initialize_db()

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO student_grades (
                student_id,
                subject,
                exam_name,
                grade,
                summary
            ) VALUES (?, ?, ?, ?, ?)
        """, (
            student_id,
            subject,
            exam_name,
            grade,
            summary
        ))
        conn.commit()

    return (
        f"Grade recorded for student '{student_id}' "
        f"in subject '{subject}' with grade {grade}."
    )
