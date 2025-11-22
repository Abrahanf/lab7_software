
CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    email VARCHAR(100),
    telefono VARCHAR(20),
    ciudad VARCHAR(50)
);

CREATE TABLE productos (
    id SERIAL PRIMARY KEY,
    producto VARCHAR(100),
    precio DECIMAL(10,2),
    stock INT,
    categoria VARCHAR(50)
);

CREATE TABLE proveedores (
    id SERIAL PRIMARY KEY,
    empresa VARCHAR(100),
    ruc VARCHAR(20),
    contacto VARCHAR(100),
    telefono VARCHAR(20),
    direccion VARCHAR(100)
);


INSERT INTO clientes (nombre, email, telefono, ciudad) VALUES
('Juan Perez', 'juan@mail.com', '999001', 'Lima'), ('Maria Lopez', 'maria@mail.com', '999002', 'Arequipa'),
('Carlos Ruiz', 'carlos@mail.com', '999003', 'Cusco'), ('Ana Torres', 'ana@mail.com', '999004', 'Trujillo'),
('Luis Diaz', 'luis@mail.com', '999005', 'Piura'), ('Elena Gomez', 'elena@mail.com', '999006', 'Tacna'),
('Pedro Silva', 'pedro@mail.com', '999007', 'Iquitos'), ('Sofia Vega', 'sofia@mail.com', '999008', 'Huancayo'),
('Diego Rios', 'diego@mail.com', '999009', 'Chiclayo'), ('Laura Paz', 'laura@mail.com', '999010', 'Juliaca'),
('Jorge Leon', 'jorge@mail.com', '999011', 'Lima'), ('Rosa Mita', 'rosa@mail.com', '999012', 'Arequipa'),
('Ivan Cruz', 'ivan@mail.com', '999013', 'Cusco'), ('Nora Sol', 'nora@mail.com', '999014', 'Trujillo'),
('Raul Gil', 'raul@mail.com', '999015', 'Piura'), ('Pia Luna', 'pia@mail.com', '999016', 'Tacna'),
('Leo Mar', 'leo@mail.com', '999017', 'Iquitos'), ('Mia Luz', 'mia@mail.com', '999018', 'Huancayo'),
('Tito Paz', 'tito@mail.com', '999019', 'Chiclayo'), ('Luz Rio', 'luz@mail.com', '999020', 'Juliaca');


INSERT INTO productos (producto, precio, stock, categoria) SELECT 'Laptop ' || generate_series, (generate_series * 100) + 1000, 10 + generate_series, 'Tecnología' FROM generate_series(1, 20);


INSERT INTO proveedores (empresa, ruc, contacto, telefono, direccion) SELECT 'Proveedor ' || generate_series, '201000' || generate_series, 'Contacto ' || generate_series, '900' || generate_series, 'Av. Principal ' || generate_series FROM generate_series(1, 20);