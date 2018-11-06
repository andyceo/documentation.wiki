Telegraf работает полностью на плагинах. Чтобы собрать какую-то метрику, надо активировать input-плагин, отправить куда=то - output-плагин. Включение плагина происходит простым упоминанием его конфига в файле конфигурации `telegraf.conf`. Если плагин не упомянут в конфигурации или закомментирован - плагин выключен.

Telegraf не умеет автоматически генерировать конфиг новой версии, объединенный с текущим. Можно получить пример конфига так:

    telegraf -sample-config > /tmp/telegraf.conf

Или, если Telegraf в докере:

    sudo docker container exec -ti <CONTAINER_ID> telegraf -sample-config > /tmp/telegraf.conf

Вот так можно создать файл конфигурации, в котором включены только сбор метрик cpu и памяти и отправка их InfluxDB:

    telegraf -sample-config -input-filter cpu:mem -output-filter influxdb > /tmp/telegraf.conf

Обычно этого и не требуется, или легко сделать вручную, т.к. в Telegraf только добавляют новых входов (inputs) и выходов (outputs).

Также можно просто посмотреть [файл конфига в репозитории](https://raw.githubusercontent.com/influxdata/telegraf/master/etc/telegraf.conf):

    curl https://raw.githubusercontent.com/influxdata/telegraf/master/etc/telegraf.conf

Когда вы создали файл конфигурации, который вас устраивает, можно посмотреть, какие метрики будут собираться:

    telegraf -config telegraf.conf -test

Telegraf соберет метрики и напечатает их в консоль.
