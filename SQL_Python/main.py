import os
import psycopg2
from psycopg2 import sql
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class PostgresDBHelper:
    """Helper class for PostgreSQL operations using OOP principles."""

    def __init__(self):
        """Initialize connection using environment variables."""
        self.conn = psycopg2.connect(
            dbname=os.getenv("PG_DBNAME", "students"),
            user=os.getenv("PG_USER", "postgres"),
            password=os.getenv("PG_PASSWORD", "password"),
            host=os.getenv("PG_HOST", "localhost"),
            port=os.getenv("PG_PORT", "5432")
        )
        self.cur = self.conn.cursor()
        print("Connected to PostgreSQL database.")

    def create_courses_table(self):
        """Create Courses table with foreign key references."""
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS Courses(
                course_id SERIAL PRIMARY KEY,
                course_name VARCHAR(100) NOT NULL,
                dept_id INT REFERENCES Departments(dept_id),
                student_id INT REFERENCES Students(student_id)
            )
        """)
        self.conn.commit()
        print("Courses table created successfully.")

    def insert_sample_courses(self):
        """Insert sample data into Courses table."""
        self.cur.execute("""
            INSERT INTO Courses (course_name, dept_id, student_id) VALUES
            ('Data Structures', 1, 1),
            ('Calculus', 2, 5),
            ('Physics I', 3, 2),
            ('Algorithms', 1, 4)
        """)
        self.conn.commit()
        print("Sample data inserted into Courses table.")

    def query_courses(self):
        """Query courses joined with Departments and Students."""
        self.cur.execute("""
            SELECT c.course_id, c.course_name, d.dept_name, s.first_name, s.last_name
            FROM Courses c
            JOIN Departments d ON c.dept_id = d.dept_id
            JOIN Students s ON c.student_id = s.student_id
        """)
        rows = self.cur.fetchall()
        for row in rows:
            print(row)
        return rows

    def close(self):
        """Close the database connection."""
        self.cur.close()
        self.conn.close()
        print("Database connection closed.")


# ---------------------- USAGE EXAMPLE ----------------------

if __name__ == "__main__":
    db_helper = PostgresDBHelper()
    db_helper.create_courses_table()
    db_helper.insert_sample_courses()
    db_helper.query_courses()
    db_helper.close()
