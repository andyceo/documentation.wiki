MinIO
=====

**MinIO** - это объектное хранилище, которое предоставляет API, совместимое с Amazon Web Services S3 и поддерживает все ключевые функции S3.

Запуск:

    docker run --name minio \
       -p 9000:9000 \
       -p 9001:9001 \
       -v /data/minio:/data \
       -e "MINIO_ROOT_USER=root" \
       -e "MINIO_ROOT_PASSWORD=123123" \
       quay.io/minio/minio server /data --console-address ":9001"
