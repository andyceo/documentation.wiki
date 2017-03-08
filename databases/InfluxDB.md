## Устанавливаем InfluxDB на сервер в Docker-контейенере

Мы будем разворачивать без поддержки SSL, без поддержки кластеров, но с заданным админ-пользователем `ADMIN_USER` и паролем по умолчанию `INFLUXDB_INIT_PWD`, который будет использован для админ-пользователя и пользователей, что будут созданы для баз из параметра `PRE_CREATE_DB`:

    sudo docker run -d --name influxdb \
        --restart always \
        -p 8083:8083 \
        -p 8086:8086 \
        -v /data/influxdb:/data \
        -e ADMIN_USER="root" \
        -e INFLUXDB_INIT_PWD="123qwe" \
        -e PRE_CREATE_DB="grafana;test" \
        tutum/influxdb:0.10
        
Удалить InfluxDB полностью, включая данные:

    sudo docker rm -f influxdb && sudo rm -rf /data/influxdb
        
Вот пример файла `init_script.influxql`, что нужен для создания одной базы данных для `grafana`:

    mcedit /tmp/init_script.influxql

    CREATE DATABASE grafana
    CREATE RETENTION POLICY "default" ON "grafana" DURATION 72h REPLICATION 1 DEFAULT
    CREATE USER grafana WITH PASSWORD '123qwe'
    GRANT READ ON grafana TO grafana

Если была передана переменная окружения `PRE_CREATE_DB`, то для каждой БД будет создан одноименный пользователь, поэтому нам нужно будет лишь сменить пароль и задать Retention Policy. Для этого, сначала подключимся к командной строке Influx:

    sudo docker exec -ti influxdb-container-name /usr/bin/influx
    
А затем в консоли выполним следующие команды:

    ALTER RETENTION POLICY "default" ON "grafana" DURATION 72h REPLICATION 1 DEFAULT
    CREATE USER grafana WITH PASSWORD '123qwe'
    GRANT READ ON grafana TO grafana
    SET PASSWORD FOR root = '123qwe'
    
Либо выполним эти команды одна за одной, через утилиту `influxdb`:

    sudo docker exec -ti influxdb-container-name /usr/bin/influx -host=127.0.0.1 -port=8086 -username=root -password="123qwe" -execute="ALTER RETENTION POLICY "default" ON "grafana" DURATION 72h REPLICATION 1 DEFAULT; CREATE USER grafana WITH PASSWORD '123qwe'; GRANT READ ON grafana TO grafana; SET PASSWORD FOR root = '123qwe'"

Также, можно установить с помощью Ansible-роли [andyceo.docker](https://galaxy.ansible.com/andyceo/docker/): [Ansible Docker config](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example_containers.yml), [Proxy Nginx virtual host configuration](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example.vhosts.yml).


## Интерфейсы на портах

- **4444**: UDP-события для именованной БД. Нужно задать переменную `UDP_DB` и открыть порт `4444`:

        -p 4444:4444/udp --expose 4444 -e UDP_DB="my_db"

- **8083**: Администрирование (не поддерживает SSL, но, вероятно, можно поставить перед influxdb проксирующий nginx)
- **8084**: HTTPS (SSL) API. Для того, чтобы InfluxDB слушал этот порт, при создании контейнера нужно установить переменную окружения `SSL_SUPPORT=true`. Также, можно задать переменную окружения `SSL_CERT`, со своим SSL-сертификатом:

        -e SSL_CERT="`awk 1 ORS='\\n' ~/cert.pem`"

- **8086**: HTTP API. Если планируете использовать HTTPS API (который находится на порту 8084), то этот порт публиковать не надо!
- **8088**: Кластеры
- **8089**: Кластеры


## Клиент командной строки InfluxDB

    sudp docker exec -ti influxdb-container-name /opt/influxdb/influx

    Connected to http://localhost:8086 version 0.9.2.1
    InfluxDB shell 0.9.2.1
    >
    
Или:

    sudo docker run --rm --net docknet -it influxdb:1.0.0-beta2 influx -host influxdb
    
Можно взять файл, который будет содержать дефолтные настройки, объединенные с текущими прочитанными из конфигурационного файла настройками:

    sudo docker exec -ti influxdb influxd config

Обычно эту команду делают, когда обновляют InfluxDB. Полученный файл можно сохранить в системе контроля версий.

### Краткие полезные команды CLI

#### Управление базами данных

- Показать базы данных: `SHOW DATABASES`
- Использовать базу данных `mydb` в будущих запросах: `USE mydb`
- Создать базу данных `mydb`: `CREATE DATABASE mydb`

#### Управление пользователями

- Показать всех пользователей и их привилегии: `SHOW USERS`
- Создать пользователя-админа: `CREATE USER <username> WITH PASSWORD 'secret_password' WITH ALL PRIVILEGES`
- Создать обычного пользователя: `CREATE USER <username> WITH PASSWORD '<password>'`
- Удалить пользователя: `DROP USER <username>`

## Пример Ansible-команд для запуска InfluxDB

    - name: Run container with InfluxDB
      docker:
        name: influxdb
        image: tutum/influxdb:0.10
        state: started
        detach: yes
        restart_policy: always
        ports:
          - 8083:8083
          - 8086:8086
        env:
          ADMIN_USER: "root"
          INFLUXDB_INIT_PWD: "123qwe"
          PRE_CREATE_DB: "grafana;test"
        volumes:
          - /data/influxdb:/data

    - name: Wait until InfluxDB port is available
      wait_for:
        port=8086
        delay=1
        timeout=20

    - name: Execute some queries to the InfluxDB
      shell: docker exec -ti influxdb /usr/bin/influx -host=127.0.0.1 -port=8086 -username="{{ influxdb.admin_user }}" -password="{{ influxdb.init_pwd }}" -execute="ALTER RETENTION POLICY "default" ON "grafana" DURATION 72h REPLICATION 1 DEFAULT; CREATE USER grafana WITH PASSWORD '{{ influxdb.users.grafana }}'; GRANT READ ON grafana TO grafana"


## Пример настройки Ansible-роли andyceo.nginx для работы с web-интерфейсом InfluxDB

Вставьте это в переменную `vhosts` (см. [ansible-role-nginx](https://github.com/andyceo/ansible-role-nginx))
 
    'influxdb':
      enabled: yes
      listen:
        - '*:80'
      root: /var/www
      name: influxdb.deploy.hosts.example.com
      nginx:
        locations:
          main:
            pattern: '/'
            includes:
              - main
            location: |
              proxy_pass http://127.0.0.1:8083;


## Ссылки

- [Time Series, метрики и статистика: знакомство с InfluxDB](https://habrahabr.ru/company/selectel/blog/245515/)
- [Официальная страница influxdb](https://influxdata.com/time-series-platform/influxdb/)
- [tutum/influxdb](https://hub.docker.com/r/tutum/influxdb/)
- [Об InfluxDB 2015-06-28](http://blog.gelin.ru/2015/06/influxdb.html)
- [Глоссарий терминов InfluxDB](https://docs.influxdata.com/influxdb/v0.10/concepts/glossary/)
- [Database Management](https://docs.influxdata.com/influxdb/v0.10/query_language/database_management/)
- [PulseDB для временных рядов](http://docslide.us/technology/pulsedb-.html)
- [Simple data visualization stack with Docker, InfluxDB and Grafana](http://davidanguita.name/articles/simple-data-visualization-stack-with-docker-influxdb-and-grafana/)
