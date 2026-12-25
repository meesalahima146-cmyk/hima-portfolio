from flask import Flask, render_template, request
import sqlite3
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "messages.db")


portfolio = {
    "name": "MEESALA HIMA SRI BINDU BHAVANI",
    "short_name": "Bhavani",
    "role": "Web Developer",
    "location": "Ravulapalem, Andhra Pradesh",
    "email": "meesalahima551@gmail.com",
    "phone": "8184867959",

    "about": (
        "I am a passionate Python Web Developer interested in "
        "developing websites and web applications. "
        "I am currently pursuing B.Tech in Computer Science "
        "and Engineering with a specialization in Data Science. "
        "I enjoy learning new technologies and improving my "
        "programming and problem-solving skills."
    ),

    "education": {
        "college": "VSM College of Engineering",
        "degree": "B.Tech",
        "branch": "CSE - Data Science",
        "year": "2024 - 2028",
        "status": "Pursuing"
    },

    "skills": [
        "Python",
        "HTML",
        "CSS",
        "SQL",
        "Machine Learning"
    ],

    "projects": [
        {
            "title": "Wine Quality Detection",
            "description": "A machine learning project to predict wine quality.",
            "technology": "Python, Machine Learning",
            "image": "images/wine.jpg"
        },
        {
            "title": "Vegetable Market Website",
            "description": "A basic vegetable market website for vegetable shop owners.",
            "technology": "Python, HTML, CSS",
            "image": "images/vegetable.jpg"
        }
    ],

    "internships": [
        {
            "company": "Oceanapps",
            "role": "Python with Machine Learning",
            "duration": "09 May 2026 - 09 June 2026",
            "description": (
                "Learned Python fundamentals, data handling, "
                "basic ML algorithms, model training and testing."
            )
        },
        {
            "company": "Oceanapps",
            "role": "Arduino Uno and Simulation - IoT",
            "duration": "20 May 2026 - 19 July 2026",
            "description": (
                "Gained practical knowledge of automation, "
                "Arduino simulation and IoT concepts."
            )
        }
    ],

    "achievements": [
        {
            "title": "Academic Topper - First Prize",
            "organization": "VSM College of Engineering",
            "year": "2025",
            "description": "Recognized for outstanding academic performance."
        }
    ],

    "certifications": [
        "NPTEL - Joy of Computing Using Python",
        "Skill India"
    ],

    "workshops": [
        {
            "title": "Circuit to Code Hackathon",
            "date": "25 - 26 March 2026"
        },
        {
            "title": "Aignite Hackathon",
            "date": "29 December 2025"
        },
        {
            "title": "Hacksprint Hackathon",
            "date": "10 - 11 September 2026"
        },
        {
            "title": "UI/UX MITRA Workshop 2K25",
            "date": "30 September - 21 October 2025"
        }
    ],

    "github": "https://github.com/meesalahima146-cmyk",
    "linkedin": "https://www.linkedin.com/in/hima-sri-bindu-bhavani-meesala-883636357",

    "profile": "profile.jpg",
    "resume": "resume.pdf"
}


def create_database():
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


create_database()


@app.route("/")
def home():
    return render_template("home.html", data=portfolio)


@app.route("/about")
def about():
    return render_template("about.html", data=portfolio)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    success = False
    error = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            error = "Please fill in all fields."

        elif (
            len(name) > 100
            or len(email) > 254
            or len(message) > 2000
        ):
            error = "One or more fields are too long."

        else:
            with sqlite3.connect(DATABASE) as connection:
                connection.execute(
                    """
                    INSERT INTO messages (name, email, message)
                    VALUES (?, ?, ?)
                    """,
                    (name, email, message)
                )

            success = True

    return render_template(
        "contact.html",
        data=portfolio,
        success=success,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)