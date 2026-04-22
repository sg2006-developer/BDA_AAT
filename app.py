from flask import Flask, render_template, jsonify, request
import pandas as pd
import os

app = Flask(__name__)

CSV_FILE = "food_orders.csv"
COMPLETED_FILE = "completed_orders.csv"


def read_orders():
    """Read pending orders from food_orders.csv"""
    if not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0:
        return pd.DataFrame(columns=["order_id", "food", "restaurant", "quantity"])
    try:
        df = pd.read_csv(CSV_FILE)
        if df.empty:
            return pd.DataFrame(columns=["order_id", "food", "restaurant", "quantity"])
        return df
    except Exception:
        return pd.DataFrame(columns=["order_id", "food", "restaurant", "quantity"])


def read_completed():
    """Read completed orders from completed_orders.csv"""
    if not os.path.exists(COMPLETED_FILE) or os.path.getsize(COMPLETED_FILE) == 0:
        return pd.DataFrame(columns=["order_id", "food", "restaurant", "quantity"])
    try:
        return pd.read_csv(COMPLETED_FILE)
    except Exception:
        return pd.DataFrame(columns=["order_id", "food", "restaurant", "quantity"])


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/api/orders")
def get_orders():
    df = read_orders()
    restaurant = request.args.get("restaurant")
    if restaurant and restaurant != "All":
        df = df[df["restaurant"] == restaurant]
    orders = df.to_dict(orient="records")
    return jsonify(orders)


@app.route("/api/completed")
def get_completed():
    df = read_completed()
    restaurant = request.args.get("restaurant")
    if restaurant and restaurant != "All":
        df = df[df["restaurant"] == restaurant]
    return jsonify(df.to_dict(orient="records"))


@app.route("/api/complete/<int:order_id>", methods=["POST"])
def complete_order(order_id):
    df = read_orders()

    # Find the order
    order_mask = df["order_id"] == order_id
    if not order_mask.any():
        return jsonify({"error": "Order not found"}), 404

    # Get the order row (take first match if duplicates)
    order_row = df[order_mask].iloc[[0]]

    # Remove from pending
    # Drop only the first occurrence
    idx = df[order_mask].index[0]
    df = df.drop(idx)
    df.to_csv(CSV_FILE, index=False)

    # Add to completed
    completed_df = read_completed()
    completed_df = pd.concat([completed_df, order_row], ignore_index=True)
    completed_df.to_csv(COMPLETED_FILE, index=False)

    return jsonify({"success": True, "order_id": order_id})


@app.route("/api/stats")
def get_stats():
    pending = read_orders()
    completed = read_completed()

    # Food counts (pending)
    food_counts = pending["food"].value_counts().to_dict() if not pending.empty else {}

    # Restaurant counts (pending)
    restaurant_counts = pending["restaurant"].value_counts().to_dict() if not pending.empty else {}

    # Total quantities
    total_pending_qty = int(pending["quantity"].sum()) if not pending.empty else 0
    total_completed_qty = int(completed["quantity"].sum()) if not completed.empty else 0

    return jsonify({
        "pending_count": len(pending),
        "completed_count": len(completed),
        "total_pending_qty": total_pending_qty,
        "total_completed_qty": total_completed_qty,
        "food_counts": food_counts,
        "restaurant_counts": restaurant_counts,
        "restaurants": sorted(pending["restaurant"].unique().tolist()) if not pending.empty else []
    })


if __name__ == "__main__":
    print("\n  Food Tracking Dashboard running at: http://localhost:5000\n")
    app.run(debug=False, port=5000)
