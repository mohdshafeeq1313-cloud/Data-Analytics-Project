from pathlib import Path
import sqlite3
from flask import Flask, render_template

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "project.db"


def get_db_connection():
    """Open a read-only SQLite connection to database/project.db."""
    conn = sqlite3.connect(f"file:{DB_PATH.as_posix()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/", methods=["GET"])
def index():
    """Render the home page with only the Show Records button."""
    return render_template(
        "index.html",
        show_records=False,
        records=[],
        chart_labels=[],
        chart_values=[],
    )


@app.route("/records", methods=["GET"])
def show_records():
    """Fetch all product records and category totals for the table and bar chart."""
    conn = get_db_connection()
    try:
        records = conn.execute(
            "SELECT product_id, product_name, category, price, quantity "
            "FROM products ORDER BY product_id"
        ).fetchall()

        grouped = conn.execute(
            "SELECT category, SUM(quantity) AS total_quantity "
            "FROM products GROUP BY category ORDER BY total_quantity DESC"
        ).fetchall()
    finally:
        conn.close()

    chart_labels = [row["category"] for row in grouped]
    chart_values = [row["total_quantity"] for row in grouped]

    return render_template(
        "index.html",
        show_records=True,
        records=records,
        chart_labels=chart_labels,
        chart_values=chart_values,
    )


if __name__ == "__main__":
    app.run(debug=True)
