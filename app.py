from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
DB = 'inventario.db'


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre  TEXT    NOT NULL,
            categoria TEXT  NOT NULL,
            precio  REAL    NOT NULL,
            stock   INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


@app.route('/')
def index():
    conn = get_db()
    productos = conn.execute('SELECT * FROM productos ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('index.html', productos=productos)


@app.route('/nuevo', methods=['GET'])
def nuevo():
    return render_template('form.html', producto=None, accion='Registrar')


@app.route('/nuevo', methods=['POST'])
def crear():
    nombre    = request.form['nombre']
    categoria = request.form['categoria']
    precio    = request.form['precio']
    stock     = request.form['stock']
    conn = get_db()
    conn.execute(
        'INSERT INTO productos (nombre, categoria, precio, stock) VALUES (?, ?, ?, ?)',
        (nombre, categoria, precio, stock)
    )
    conn.commit()
    conn.close()
    return redirect(url_for('index'))


@app.route('/editar/<int:id>', methods=['GET'])
def editar(id):
    conn = get_db()
    producto = conn.execute('SELECT * FROM productos WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('form.html', producto=producto, accion='Actualizar')


@app.route('/editar/<int:id>', methods=['POST'])
def actualizar(id):
    nombre    = request.form['nombre']
    categoria = request.form['categoria']
    precio    = request.form['precio']
    stock     = request.form['stock']
    conn = get_db()
    conn.execute(
        'UPDATE productos SET nombre=?, categoria=?, precio=?, stock=? WHERE id=?',
        (nombre, categoria, precio, stock, id)
    )
    conn.commit()
    conn.close()
    return redirect(url_for('index'))


@app.route('/eliminar/<int:id>')
def eliminar(id):
    conn = get_db()
    conn.execute('DELETE FROM productos WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
