from flask import Flask
import os

app = Flask(__name__)

COUNT_FILE = "count.txt"

def get_count():
    if not os.path.exists(COUNT_FILE):
        with open(COUNT_FILE, "w") as f:
            f.write("0")

    with open(COUNT_FILE, "r") as f:
        return int(f.read())

def save_count(count):
    with open(COUNT_FILE, "w") as f:
        f.write(str(count))

@app.route("/")
def home():
    count = get_count() + 1
    save_count(count)
    return f"""
    <h1>👀 Website Visit Counter</h1>
    <h2>Total Visits: {count}</h2>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)