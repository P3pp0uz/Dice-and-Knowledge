import os

# Tests must never call the real Groq API and must not touch the real database:
# these values are set before the app is imported, so the fake AI and an
# in-memory SQLite database are used (fast, free and always the same result).
os.environ["GROQ_API_KEY"] = ""
os.environ["DB_PATH"] = ":memory:"
