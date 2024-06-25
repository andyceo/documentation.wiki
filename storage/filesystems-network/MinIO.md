MinIO
=====

**MinIO** - это объектное хранилище, которое предоставляет API, совместимое с Amazon Web Services S3 и поддерживает все ключевые функции S3.

Первый запуск:

    sudo mkdir /data/minio

    sudo docker run --rm --name minio -p 9000:9000 -p 9001:9001 -v /data/minio:/data \
       quay.io/minio/minio server /data --console-address ":9001"

Можно указать переменные `-e "MINIO_API_ROOT_ACCESS=off" -e "MINIO_ROOT_USER=root" -e "MINIO_ROOT_PASSWORD=12345678"` для включения так называемого внешнего root-пользователя в обход любых пользователей, созданных в интерфейсе. По умолчанию, этот внешний пользователь будет включен со следующими значениями логин:пароль: `minioadmin:minioadmin`.

Первым делом нужно создать пользователя-админа в интерфейсе: `root:password`, а при последующих запусках, отключать внешнего root-пользователя:

    sudo docker run --name minio -p 9000:9000 -p 9001:9001 -v /data/minio:/data -e "MINIO_API_ROOT_ACCESS=off" \
       quay.io/minio/minio server /data --console-address ":9001"


## Настройка MinIO за Nginx прокси

В целом все стандартно, как и для остальных хостов (особенно первоначальное получение сертификата).

- [Configure NGINX Proxy for MinIO Server](https://min.io/docs/minio/linux/integrations/setup-nginx-proxy-with-minio.html)
- [Generate Let’s Encrypt certificate using Certbot for MinIO](https://min.io/docs/minio/linux/integrations/generate-lets-encrypt-certificate-using-certbot-for-minio.html)
