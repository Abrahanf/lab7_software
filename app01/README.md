

docker build -t app01 .
docker run -d -p 3000:3000 --name flask-01 app01
docker run -d -p 4000:3000 --name flask-02 app01
