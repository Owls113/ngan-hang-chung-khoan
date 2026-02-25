function predict() {
    let stock = document.getElementById("stock").value;
    let days = document.getElementById("days").value;

    if (stock === "") {
        alert("Vui lòng nhập mã cổ phiếu!");
        return;
    }

    // Fake kết quả demo
    let fakePrice = 50000 + days * 120;

    document.getElementById("result").innerHTML =
        `📊 Mã <b>${stock}</b><br>
         ⏱ Sau ${days} ngày<br>
         💰 Giá dự đoán: <b>${fakePrice.toLocaleString()} VND</b>`;
}
