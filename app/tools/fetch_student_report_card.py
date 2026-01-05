import sqlite3
from pathlib import Path


DB_PATH = Path("student_grades.sqlite")


def fetch_student_report_card(
    student_name: str,
    student_grade: str
) -> dict:
    """
    Fetch all exam records of a student.
    """

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT
                subject,
                exam_title,
                total_questions,
                correct_answers,
                wrong_answers,
                final_grade,
                teacher_notes,
                created_at
            FROM student_grades
            WHERE student_name = ?
              AND student_grade = ?
            ORDER BY created_at ASC
        """, (student_name, student_grade))

        rows = cursor.fetchall()

    return {
        "student_name": student_name,
        "student_grade": student_grade,
        "records": [
            {
                "subject": r[0],
                "exam_title": r[1],
                "total_questions": r[2],
                "correct_answers": r[3],
                "wrong_answers": r[4],
                "final_grade": r[5],
                "teacher_notes": r[6],
                "date": r[7],
            }
            for r in rows
        ]
    }
