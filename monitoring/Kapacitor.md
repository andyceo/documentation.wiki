Документация верна для Kapacitor v1.5.x


### Ключевые понятия

- tasks
    - stream
    - batch
- recordings
- replays - проигрывает recording на task
- alerts
    - events
    - handlers
- configs (overrides)
- storage (inner storage rebuild)
- logging (technical preview only)
- testing services (тестиует influxdb, slack, etc)


### Kapacitor Docker Hub Container

- EXPOSED PORTS: 9092 (HTTP API)
- VOLUMES: /var/lib/kapacitor

Если управляем Kapacitor через конфигурационный файл и первоначальной загрузкой (папка, откуда Kapacitor может взять шаблоны, задачи), то придется прокинуть и такой том: `/etc/kapacitor`. Как альтернатива, можно управлять с помощью переменных окружения, а задачи и алерты задавать через HTTP API.

See:

- https://github.com/influxdata/influxdata-docker/blob/master/kapacitor/1.5/alpine/Dockerfile
- https://docs.influxdata.com/kapacitor/v1.5/introduction/install-docker/


### Kapacitor HTTP API

Порт: 9092, прокинут в контейнере

Есть HTTP API, по которому можно ставить задачи Капаситору и вообще взаимодействовать с ним. Клиент командной строки использует это API.

See https://docs.influxdata.com/kapacitor/v1.5/working/api/


### TICKScript

Одинарные и двойные кавычки работают по-разному! Значения надо брать в одинарные кавычки, названия полей - в двойные.


### Разное

Для работы Kapacitor потребуется указать админский (рутовый) аккаунт от InfluxDB, для того, чтобы Kapacitor могу управлять подписками и подписываться самостоятельно на новые базы.

Можно настроить Kapacitor так, чтобы ему не требовались админские права, но в этом случае придется управлять подписками самостоятельно.

Лучше брать данные из InlfuxDB для Kapacitor через механизм подписок (SUBSCRIBES), чем натравливать Telegraf на Kapacitor и затем из Kapacitor передавать данные для сохранения в InfluxDB (это возможно сделать), потому что Kapacitor плохо работает с out-of-order данными (идущими не по-порядку).
