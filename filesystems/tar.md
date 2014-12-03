## Создание архивов .tar/.tar.gz

Создать .tar (без сжатия):

    tar cf file.tar /full/path 

Создать .tar.gz/.tgz (архив GZip):

    tar czf file.tar.gz /full/path
    tar czf file.tgz /full/path

## Распаковка архивов .tar/.tar.gz

tar xf file.tar — распаковать обычный .tar (без сжатия)

tar -xzvf file.tar.gz — распаковать .tar.gz (запакованны GZip-ом)

Распаковать архив .gz (GZip, без TAR)

gunzip file.gz — распаковать обычный .gz (GZip, без TAR. Распаковываемый архив должен иметь права на исполнение: chmod +x file.gz)
