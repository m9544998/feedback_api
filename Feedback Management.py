from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)
DATABASE = "feedback.db"
def get_db():

    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    return conn
def init_db():

    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS feedback(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        message TEXT NOT NULL
    )
    """)
    conn.commit()
    conn.close()

init_db()
@app.route("/feedback", methods=["POST"])
def add_feedback():

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Data required"
        }), 400

    name = data.get("name")
    message = data.get("message")

    if not name or not message:
        return jsonify({
            "error": "name and message are required"
        }), 400

    try:

        conn = get_db()

        cursor = conn.execute(
            """
            INSERT INTO feedback(name, message)
            VALUES (?, ?)
            """,
            (name, message)
        )

        conn.commit()

        feedback_id = cursor.lastrowid

        conn.close()

        return jsonify({
            "message": "Feedback added",
            "feedback_id": feedback_id
        }), 201

    except sqlite3.Error as e:

        return jsonify({
            "error": str(e)
        }), 500


@app.route("/feedback", methods=["GET"])
def get_feedback():

    try:

        conn = get_db()

        data = conn.execute(
            "SELECT * FROM feedback"
        ).fetchall()

        conn.close()

        return jsonify([
            dict(row)
            for row in data
        ])

    except sqlite3.Error as e:

        return jsonify({
            "error": str(e)
        }), 500

@app.route("/feedback/<int:id>", methods=["DELETE"])
def delete_feedback(id):

    try:

        conn = get_db()

        item = conn.execute(
            "SELECT * FROM feedback WHERE id=?",
            (id,)
        ).fetchone()

        if item is None:

            conn.close()

            return jsonify({
                "error": "Feedback not found"
            }), 404

        conn.execute(
            "DELETE FROM feedback WHERE id=?",
            (id,)
        )
        conn.commit()
        conn.close()
        return jsonify({
            "message": "Feedback deleted"
        })

    except sqlite3.Error as e:

        return jsonify({
            "error": str(e)
        }), 500
if __name__ == "__main__":
    app.run(debug=True)