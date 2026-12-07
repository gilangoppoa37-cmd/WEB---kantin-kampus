
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

menu = [
    {"nama": "Rice Bowl Chicken Teriyaki", "harga": 22000},
    {"nama": "Rice Bowl Beef Blackpepper", "harga": 25000},
    {"nama": "Chicken Katsu Curry", "harga": 23000},
    {"nama": "Spaghetti Carbonara", "harga": 20000},
    {"nama": "Dimsum Mentai", "harga": 18000},
    {"nama": "Matcha Latte", "harga": 15000},
    {"nama": "Strawberry Yakult", "harga": 12000},
    {"nama": "Mango Squash", "harga": 10000},
    {"nama": "Chocolate Milk", "harga": 13000},
    {"nama": "Lemon Tea", "harga": 8000}
]

@app.route("/", methods=["GET", "POST"])
def index():
    hasil = []
    total = 0
    diskon = 0

    if request.method == "POST":
        for i, item in enumerate(menu):
            jumlah = int(request.form.get(str(i), 0))
            if jumlah > 0:
                subtotal = jumlah * item["harga"]
                total += subtotal
                hasil.append({
                    "nama": item["nama"],
                    "jumlah": jumlah,
                    "subtotal": subtotal
                })

        persen = int(request.form.get("diskon", 0))
        potongan = round(total * persen / 100)
        total_bayar = total - potongan

        return render_template(
            "index.html",
            menu=menu,
            hasil=hasil,
            total=total,
            diskon=potongan,
            total_bayar=total_bayar
        )

    return render_template(
        "index.html",
        menu=menu,
        hasil=hasil,
        total=0,
        diskon=0,
        total_bayar=0
    )

if __name__ == "__main__":
    app.run()
