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
    cur.execute('SELECT * FROM proveedores ORDER BY id ASC;')
    data = cur.fetchall()
    conn.close()
    return render_template('index.html', proveedores=data, instancia="APP-PROVEEDORES (3003)")

@app.route('/add', methods=['POST'])
def add_prov():
    if request.method == 'POST':
        empresa = request.form['empresa']
        ruc = request.form['ruc']
        contacto = request.form['contacto']
        telefono = request.form['telefono']
        direccion = request.form['direccion']
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('INSERT INTO proveedores (empresa, ruc, contacto, telefono, direccion) VALUES (%s, %s, %s, %s, %s)', (empresa, ruc, contacto, telefono, direccion))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

@app.route('/edit/<id>')
def get_prov(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM proveedores WHERE id = %s', (id,))
    data = cur.fetchall()
    conn.close()
    return render_template('edit.html', prov=data[0])

@app.route('/update/<id>', methods=['POST'])
def update_prov(id):
    if request.method == 'POST':
        empresa = request.form['empresa']
        ruc = request.form['ruc']
        contacto = request.form['contacto']
        telefono = request.form['telefono']
        direccion = request.form['direccion']
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('UPDATE proveedores SET empresa=%s, ruc=%s, contacto=%s, telefono=%s, direccion=%s WHERE id=%s', (empresa, ruc, contacto, telefono, direccion, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

@app.route('/delete/<string:id>')
def delete_prov(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM proveedores WHERE id = {0}'.format(id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3003, debug=True)