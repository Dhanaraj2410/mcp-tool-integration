
from mcp.server import MCPServer

mcp = MCPServer("Advanced Student Assistant")

STUDENTS = {
    "rahul": {
        "name": "Rahul",
        "age": 22,
        "subjects": {
            "Python": 85,
            "Machine Learning": 78,
            "Database": 90,
            "Computer Vision": 72
        }
    },
    "priya": {
        "name": "Priya",
        "age": 21,
        "subjects": {
            "Python": 92,
            "Machine Learning": 88,
            "Database": 84,
            "Computer Vision": 90
        }
    }
}


@mcp.tool()
def get_student(student_name: str) -> dict:
    """Get a student's profile, subjects, and marks."""
    print(f"[MCP] get_student called: {student_name}")

    student = STUDENTS.get(student_name.lower())

    if student is None:
        return {"error": "Student not found"}

    return student


@mcp.tool()
def calculate_marks(student_name: str) -> dict:
    """Calculate total marks and percentage for a student."""
    print(f"[MCP] calculate_marks called: {student_name}")

    student = STUDENTS.get(student_name.lower())

    if student is None:
        return {"error": "Student not found"}

    subjects = student["subjects"]
    total = sum(subjects.values())
    maximum = len(subjects) * 100
    percentage = round(total / maximum * 100, 2)

    return {
        "name": student["name"],
        "total_marks": total,
        "maximum_marks": maximum,
        "percentage": percentage
    }


@mcp.tool()
def calculate_grade(percentage: float) -> dict:
    """Calculate a grade using percentage thresholds."""
    print(f"[MCP] calculate_grade called: {percentage}")

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "Needs improvement"

    return {
        "percentage": percentage,
        "grade": grade
    }
