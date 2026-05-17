from flask import Flask, render_template, send_from_directory

app = Flask(__name__)

books = [

    {
        "title": "Janaat Ka Bayaan",
        "author": "Mohammad Iqbal Kailani",
        "image": "janaat.png",
        "pdf": "/books/janaat-ka-bayan.pdf"
    },

    {
        "title": "Seerat Umar Farooq",
        "author": "Dr Ali Muhammad As Salabi",
        "image": "umarfarooq.png",
        "pdf": "/books/umarfarooq.pdf"
    },

    {
        "title": "Umar Bin Khattab",
        "author": "Islamic Book",
        "image": "umarkhattab.png",
        "pdf": "/books/umarkhattab.pdf"
    },

    {
        "title": "Khutbanah Hajjatual Widaa",
        "author": "Islamic Book",
        "image": "khutba.png",
        "pdf": "/books/khutbanah-hajjatual-widaa.pdf"
    },
    
    {
        "title": "Kitab ul Shafahat",
        "author": "Mohammad Iqbal Kailani",
        "image": "Shafahat.png",
        "pdf": "/books/Shafahat.pdf"
    }


]

@app.route('/')
def home():
    return render_template('index.html', books=books)

@app.route('/books/<path:filename>')
def open_book(filename):
    return send_from_directory('books', filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')