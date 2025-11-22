

docker build -t app02 .
docker run -d -p 3000:3000 --name flask-01 app01
docker run -d -p 4000:3000 --name flask-02 app02
