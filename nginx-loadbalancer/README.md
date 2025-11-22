# Paso 1: Crear la estructura de archivos

mkdir nginx-loadbalancer
cd nginx-loadbalancer

# Paso 2: Crear el archivo de configuración de Nginx

events {
    worker_connections 1024;
}

http {
    upstream backend {
        server host.docker.internal:3000;
        server host.docker.internal:4000;
    }

    server {
        listen 80;
        
        location / {
            proxy_pass http://backend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
    }
}

# Paso 3 Usando Docker Compose
## Crea un archivo docker-compose.yml:

version: '3.8'

services:
  nginx:
    image: nginx:alpine
    container_name: nginx-lb
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
    extra_hosts:
      - "host.docker.internal:host-gateway"
    restart: unless-stopped

- Luego ejecuta:

docker-compose up -d
