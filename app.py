from flask import Flask, render_template, request, redirect, url_for, flash
from database import get_conn, init_db, now, TAGS, CHANNELS

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
init_db()


@app.route("/")
def home():
    return redirect(url_for("items"))


@app.route("/items")
def items():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM items WHERE deleted=0 ORDER BY tag, name").fetchall()
    conn.close()
    grouped = {}
    for r in rows:
        grouped.setdefault(r["tag"], []).append(r)
    return render_template("items.html", grouped=grouped, tags=TAGS, channels=CHANNELS)


@app.route("/items/add", methods=["POST"])
def add_item():
    name = request.form["name"].strip()
    tag = request.form["tag"]
    channel = request.form.get("channel") or None
    price = float(request.form.get("price") or 0)
    opening_stock = float(request.form.get("opening_stock") or 0)

    if not name:
        flash("Item name cannot be empty.")
        return redirect(url_for("items"))

    conn = get_conn()
    conn.execute(
        """INSERT INTO items (name, tag, channel, price, opening_stock, closing_stock, created_at, updated_at)
           VALUES (?,?,?,?,?,?,?,?)""",
        (name, tag, channel, price, opening_stock, opening_stock, now(), now())
    )
    conn.commit()
    conn.close()
    flash(f'"{name}" added under {tag}.')
    return redirect(url_for("items"))


@app.route("/items/edit/<int:item_id>", methods=["POST"])
def edit_item(item_id):
    name = request.form["name"].strip()
    tag = request.form["tag"]
    channel = request.form.get("channel") or None
    price = float(request.form.get("price") or 0)

    conn = get_conn()
    conn.execute(
        "UPDATE items SET name=?, tag=?, channel=?, price=?, updated_at=? WHERE id=?",
        (name, tag, channel, price, now(), item_id)
    )
    conn.commit()
    conn.close()
    flash(f'"{name}" updated.')
    return redirect(url_for("items"))


@app.route("/items/delete/<int:item_id>")
def delete_item(item_id):
    conn = get_conn()
    conn.execute("UPDATE items SET deleted=1, updated_at=? WHERE id=?", (now(), item_id))
    conn.commit()
    conn.close()
    flash("Item deleted.")
    return redirect(url_for("items"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
