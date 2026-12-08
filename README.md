# Flask Routing & Web Form

Tugas praktik mengubah halaman form login HTML terpisah menjadi terintegrasi dengan routing Flask Python (`@app.route()`), `render_template()`, HTTP methods (`GET` dan `POST`), serta file statis (`static/`).

## Struktur Folder

- `app.py` : Routing utama Flask (`/`, `/login`, `/success/<name>`)
- `templates/login.html` : Halaman form login
- `templates/success.html` : Halaman hasil login
- `static/style.css` : Styling tampilan halaman
- `static/script.js` : File JavaScript statis

## Cara Menjalankan

```bash
python app.py
```

Lalu buka `http://127.0.0.1:5000/` di browser.
