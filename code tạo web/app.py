from flask import Flask, render_template, request
from model import load_data, get_bank_data   # nhớ phải có get_bank_data
import pandas as pd

app = Flask(__name__)

@app.route("/")
def index():
    df = load_data()
    data = df.head(10).to_dict(orient="records")
    return render_template("index.html", data=data)


@app.route("/predict", methods=["POST"])
def predict():
    stock = request.form["stock"]
    start_date = request.form["start_date"]
    end_date = request.form["end_date"]

    df = get_bank_data(stock)

    # Chuyển cột Date sang datetime
    df["Date"] = pd.to_datetime(df["Date"])

    # Lọc theo khoảng thời gian
    filtered = df[(df["Date"] >= start_date) & (df["Date"] <= end_date)]

    if filtered.empty:
        return render_template("index.html", prediction="Không có dữ liệu trong khoảng này")

    start_price = filtered["Close"].iloc[0]
    end_price = filtered["Close"].iloc[-1]

    percent_change = ((end_price - start_price) / start_price) * 100

    result = f"Giá thay đổi {percent_change:.2f}% từ {start_date} đến {end_date}"

    return render_template("index.html", prediction=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)