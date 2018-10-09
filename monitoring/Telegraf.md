Telegraf не умеет автоматически генерировать конфиг новой версии, объединенный с текущим. Можно получить пример конфига так:

    https://raw.githubusercontent.com/influxdata/telegraf/master/etc/telegraf.conf

Или, если Telegraf в докере:

    sudo docker container exec -ti <CONTAINER_ID> telegraf -sample-config > /tmp/telegraf.conf

Обычно этого и не требуется, или легко сделать вручную, т.к. в Telegraf только добавляют новых входов (inputs) и выходов (outputs).

Также можно посмотреть этот [файл конфига в репозитории](https://raw.githubusercontent.com/influxdata/telegraf/master/etc/telegraf.conf).
