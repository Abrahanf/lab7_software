from flask import Flask, render_template, request, redirect, url_for
import psycopg2
import os

app = Flask(__name__)

# CONFIGURACIÓN UTF-8 PARA EVITAR EL ERROR RARO DE WINDOWS
os.environ["PGCLIENTENCODING"] = "utf-8"

def get_db_connection():
    # CAMBIA LA CONTRASEÑA '1234' SI ES NECESARIO
    conn = psycopg2.connect("postgresql://postgres:1234@localhost:5432/lab07_db")
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM clientes ORDER BY id ASC;')
    data = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('index.html', clientes=data, instancia="APP-CLIENTES (3001)")

@app.route('/add', methods=['POST'])
def add_cliente():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        ciudad = request.form['ciudad']
        
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('INSERT INTO clientes (nombre, email, telefono, ciudad) VALUES (%s, %s, %s, %s)',
                    (nombre, email, telefono, ciudad))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

@app.route('/edit/<id>', methods=['POST', 'GET'])
def get_cliente(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('SELECT * FROM clientes WHERE id = %s', (id,))
    data = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('edit.html', cliente=data[0])

@app.route('/update/<id>', methods=['POST'])
def update_cliente(id):
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        ciudad = request.form['ciudad']
        
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            UPDATE clientes
            SET nombre = %s, email = %s, telefono = %s, ciudad = %s
            WHERE id = %s
        """, (nombre, email, telefono, ciudad, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

@app.route('/delete/<string:id>')
def delete_cliente(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM clientes WHERE id = {0}'.format(id))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3001, debug=True)