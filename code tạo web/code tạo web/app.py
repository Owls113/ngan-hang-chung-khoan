from flask import Flask, render_template, request
from model import load_data, get_bank_data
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

    if df is None or df.empty:
        return render_template(
            "index.html",
            data=data,
            error="Mã cổ phiếu không tồn tại hoặc không có dữ liệu"
    )
    # Chuyển Date sang datetime
    df["Date"] = pd.to_datetime(df["Date"])
    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)

    # Lọc theo khoảng ngày
    filtered = df[(df["Date"] >= start_date) & (df["Date"] <= end_date)]

    # Load lại data để không bị lỗi
    df_main = load_data()
    data = df_main.head(10).to_dict(orient="records")

    if filtered.empty:
        return render_template(
            "index.html",
            data=data,
            error="Không có dữ liệu trong khoảng thời gian này"
        )

    start_price = filtered["Close"].iloc[0]
    end_price = filtered["Close"].iloc[-1]

    percent_change = ((end_price - start_price) / start_price) * 100

    return render_template(
        "index.html",
        data=data,
        percent_change=round(percent_change, 2),
        start_date=start_date.strftime("%d-%m-%Y"),
        end_date=end_date.strftime("%d-%m-%Y")
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)