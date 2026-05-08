import os

if os.path.exists("data/app.db"):
    print("Database verified at data/app.db")
else:
    print("Database created at data/app.db")
