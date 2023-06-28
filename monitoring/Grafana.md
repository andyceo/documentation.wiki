## Установка Grafana через Docker-контейнер

    sudo docker run \
      -d \
      -p 3000:3000 \
      --name=grafana \
      --restart always \
      -e "GF_SERVER_ROOT_URL=http://grafana.example.com" \
      -e "GF_SECURITY_ADMIN_PASSWORD=123qwe" \
      -v /data/grafana/data:/var/lib/grafana \
      -v /data/grafana/log:/var/log/grafana \
      -v /data/grafana/conf:/etc/grafana \
      grafana/grafana:2.6.0

Полное удаление, со всеми данными:

    sudo docker rm -f grafana && sudo rm -rf /data/grafana

Также, можно установить с помощью Ansible-роли [andyceo.docker](https://galaxy.ansible.com/andyceo/docker/): [Ansible Docker config](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example_containers.yml), [Proxy Nginx virtual host configuration](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example.vhosts.yml).


## Перенос данных из одной установки Grafana в другую

Чтобы перенести одну графану в другую, достаточно просто скопировать папку `/var/lib/grafana` в соответствующую папку другой графаны.

1. Сначала зайдем внутрь контейнера:

        sudo docker exec -ti grafana bash

2. Остановим демон графаны:

        service grafana-server stop

3. Сделаем бекап папки `/var/lib/grafana`:

        tar czf grafana.tgz /var/lib/grafana

4. Запустим демон графаны снова:

        service grafana-server start

5. Выйдем из контейнера

6. Скопируем архив из контейнера в хост-систему для последующей работы с ним:

        sudo docker cp <containerId>:/file/path/within/container /host/path/target

Ссылки:

- [Grafana](http://grafana.org/)
- [Grafana main Github repository](https://github.com/grafana/grafana) (see Dockerfile and `/packaging` dir for Docker builds details)
- [The official Grafana docker image](https://hub.docker.com/r/grafana/grafana/)
- [Grafana Configuration](http://docs.grafana.org/installation/configuration/)
- [Using InfluxDB + Grafana to Display Network Statistics](http://lkhill.com/using-influxdb-grafana-to-display-network-statistics/)


## Обновление плагинов Grafana в Docker

    sudo docker container exec -ti <CONTAINER-ID> /usr/share/grafana/bin/grafana cli plugins update-all
    sudo docker container restart <CONTAINER-ID>

Также можно зайти в контейнер и выполнять в нем операции:

    sudo docker container exec -ti <CONTAINER-ID> sh
    grafana cli plugins ls
    grafana cli plugins update-all
    grafana cli plugins remove <PLUGIN-NAME>
