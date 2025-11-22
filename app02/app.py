from flask import Flask, render_template, request, redirect, url_for
import psycopg2
import os

app = Flask(__name__)
os.environ["PGCLIENTENCODING"] = "utf-8"

def get_db_connection():
    conn = psycopg2.connect("postgresql://postgres:1234@localhost:5432/lab07_db")
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM productos ORDER BY id ASC;')
    data = cur.fetchall()
    conn.close()
    return render_template('index.html', productos=data, instancia="APP-PRODUCTOS (3002)")

@app.route('/add', methods=['POST'])
def add_prod():
    if request.method == 'POST':
        producto = request.form['producto']
        precio = request.form['precio']
        stock = request.form['stock']
        categoria = request.form['categoria']
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('INSERT INTO productos (producto, precio, stock, categoria) VALUES (%s, %s, %s, %s)', (producto, precio, stock, categoria))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

@app.route('/edit/<id>')
def get_prod(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM productos WHERE id = %s', (id,))
    data = cur.fetchall()
    conn.close()
    return render_template('edit.html', prod=data[0])

@app.route('/update/<id>', methods=['POST'])
def update_prod(id):
    if request.method == 'POST':
        producto = request.form['producto']
        precio = request.form['precio']
        stock = request.form['stock']
        categoria = request.form['categoria']
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('UPDATE productos SET producto=%s, precio=%s, stock=%s, categoria=%s WHERE id=%s', (producto, precio, stock, categoria, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

@app.route('/delete/<string:id>')
def delete_prod(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM productos WHERE id = {0}'.format(id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3002, debug=True)