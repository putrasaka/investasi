from flask import Flask, render_template, request
import yfinance as yf
import pandas as pd

app = Flask(__name__, template_folder='../templates', static_folder='../static')

@app.route('/')
def main():
    return render_template('templates/index.html')

@app.route('/hitung', methods=['GET', 'POST'])
def hitung():
    if request.method == 'POST':
        modal = int(request.form['modal'])
        bunga = int(request.form['bunga'])
        tahun = int(request.form['tahun'])
        tahun2 = int(request.form['tahun2'])
        th = tahun2 - tahun
        keuntungan = modal * (bunga / 100) * th
        total = modal + keuntungan
        return render_template('templates/hitung.html', keuntungan=keuntungan, total=total)
    return render_template('templates/hitung.html', keuntungan=None, total=None)

@app.route('/saham', methods=['GET', 'POST'])
def saham():
    if request.method == 'POST':
        # Ambil data dari form
        modal = int(request.form['modal'])
        ticker = request.form['saham']
        tahun = int(request.form['tahun'])
        data = yf.download(ticker, start=tahun)
        data.columns = data.columns.droplevel(1)

        price_start = data['Close'].iloc[0]
        price_end = data['Close'].iloc[-1]
        jumlah_saham = modal / price_start
        nilai_akhir = jumlah_saham * price_end
        keuntungan = nilai_akhir - modal 
        percentage = (keuntungan / modal) * 100
        total = modal + keuntungan

        return render_template('templates/saham.html', keuntungan=keuntungan, percentage=percentage, total=total, price_start=price_start, price_end=price_end)
    return render_template('templates/saham.html', keuntungan=None, percentage=None, total=None, price_start=None, price_end=None)


if __name__ == "__main__":
    app.run(debug=True)
