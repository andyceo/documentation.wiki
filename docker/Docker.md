## Установка Docker на Ubuntu

Подробно установка описана на официальной странице [Get Docker CE for Ubuntu](https://docs.docker.com/install/linux/docker-ce/ubuntu/).

Также можно установить через Ansible с помощью роли [andyceo.docker](https://github.com/andyceo/ansible-role-docker), которая следует лучшим практикам, описанным в официальной документации.


## Удаление Docker полностью

Если нода в кластере Swarm:

    sudo docker swarm leave

Потом удаляем Docker:

    sudo apt purge docker-ce

Подчищаем папки Docker:

    sudo rm -rf /var/lib/docker /etc/docker


## Основные команды

1. Создание образа (image) из Dockerfile:

        sudo docker image build -t andyceo/your_container_name .

1. Если создание образа закончилось неудачно, файловую систему в контейнере можно посмотреть, запустив контейнер на основе последнего удачного образа (docker создает промежуточный образ каждый раз, когда выполняет инструкции в Dockerfile), см. раздел **Манипуляции с файловой системой образа и контейнера**:

        sudo docker container run --rm -it <id_of_the_last_success_container> bash -il

1. Показать активные контейнеры:

        sudo docker container ps

1. Показать все контейнеры:

        sudo docker container ps -a

1. Показать все остановленные контейнеры:

        sudo docker container ps -a -f status=exited

1. Показать образы:

        sudo docker image ls

1. Запустить контейнер на основе образа andyceo/your_container_name, пробросить порт 80 в контейнере на порт 8082 на хосте и освободить терминал (-d):

        sudo docker container run -d -p 8082:80 -t -i --name dokuwiki andyceo/your_container_name

1. Выполнить команду в работающем контейнере:

        sudo docker container exec -ti dokuwiki bash -il

1. Посмотреть внешние томы (volumes) контейнера с именем `example`

        sudo docker container inspect --format "{{ .Mounts }}" example
        
    Все volumes для которых не указан путь расположения на хосте (левая часть `/host/path/to/data:/container/to/data`) хранятся в директории `/var/lib/docker/volumes/<хэш volume>/_data/`. Таким образом, можно просто исследовав все директории в `/var/lib/docker/volumes/` и найти необходимый.

1. Найти неиспользуемые (зависшие, dangled, orphaned) volumes:

        sudo docker volume ls -f dangling=true

1. Удалить неиспользуемые volumes:

        sudo docker volume rm $(sudo docker volume ls -qf dangling=true)

    подробнее про управление данными в контейнере: https://docs.docker.com/engine/userguide/dockervolumes/

1. Посмотреть логи контейнера, последние 10 строк (`--tail 10`) и следить за новыми (`-f`):

        sudo docker container logs -f --tail 10 containername

    Найти файл где хранятся логи:

        sudo docker container inspect --format='{{.LogPath}}' containername

    Записать логи в отдельные два файла (нормальный вывод и вывод ошибок):

        sudo docker container logs containername > /tmp/stdout.log 2>/tmp/stderr.log

    Записать логи контейнера в один файл, без разделения:

        sudo docker container logs containername >& /tmp/stdoutandstderr.log

    См. [how to redirect docker logs to a single file?](https://stackoverflow.com/questions/41144589/how-to-redirect-docker-logs-to-a-single-file)

1. Остановить контейнер:

        sudo docker container stop dokuwiki

1. Удалить остановленный контейнер:

        sudo docker container rm dokuwiki

1. Остановить и удалить контейнер:

        sudo docker container rm -f dokuwiki
        
1. Посмотреть все остановленные контейнеры

        sudo docker container ps -f status=exited

1. Удалить все остановленные контейнеры

        sudo docker container rm $(sudo docker ps -q -f status=exited)

1. Удалить образ:

        sudo docker image rm dokuwiki

1. Удалить старые, неиспользуемые образы

        sudo docker image rm -f $(sudo docker images | grep "<none>" | awk "{print \$3}")

1. Более дружелюбный `docker container ps` (без переноса строк)

        sudo docker container ps -q | xargs sudo docker container inspect --format '{{printf "%.12s\t%s" .Id .Config.Cmd}}'

    или

        sudo docker container ps | less -S

1. Остановить/удалить все контейнеры:

        sudo docker container stop $(sudo docker ps -q)
        sudo docker container rm $(sudo docker ps -q)
        
    Ключ `–q` или `–quiet` заставляет команду `ps` возвращать только идентификаторы контейнеров
    
    Команда `stop` по умолчанию посылает сигнал **SIGTERM** корневому процессу контейнера (PID=1), и если процесс не завершается по таймауту (10 секунд по умолчанию), посылается сигнал **SIGKILL**. Можно контролировать таймаут:

        sudo docker container stop --time=30 foo

    Если вы хотите правильно останавливать контейнеры (разные приложения требуют разных сигналов для корректной остановки), можно почитать [Gracefully Stopping Docker Containers](https://www.ctl.io/developers/blog/post/gracefully-stopping-docker-containers/)
    
1. Посмотреть логи демона Docker в Ubuntu:

        sudo sudo journalctl -fu docker.service

    В старых Ubuntu без systemd:

        sudo tail -f /var/log/upstart/docker.log

    Подробнее и для других операционных систем можно глянуть эту страницу: [Where is the Docker daemon log?](https://stackoverflow.com/questions/30969435/where-is-the-docker-daemon-log)

1. Посмотреть список процессов в контейнере:

        sudo docker container top CONTAINER_NAME

    Также, можно выяснить, в каком из контейнеров выполняется процесс с id = 21030:

        for i in `sudo docker container ps -q`; do echo $i && sudo docker container top $i | grep 21030 -C 10 ; done

1. Поиграться с последним образом системы Alpine в интерактивном режиме, а потом сразу же удалить контейнер:

        docker container run --rm -it alpine /bin/sh

    Отсоединиться от контейнера, не прекращая его работу: Ctrl-P Ctrl-Q. Для экспериментов с предустановленным Python 3:

        docker container run --rm -it python:3.6.0-alpine /bin/sh


Полезные ссылки:

- [Хорошая шпаргалка по командам Docker](https://github.com/wsargent/docker-cheat-sheet)
- [List containers with name and IP](https://gist.github.com/ipedrazas/2c93f6e74737d1f8a791)


## Манипуляции с файловой системой образа и контейнера

1. Если создание образа закончилось неудачно, файловую систему в контейнере можно посмотреть, запустив контейнер на основе последнего удачного образа (docker создает промежуточный образ каждый раз, когда выполняет инструкции в Dockerfile):

        sudo docker container run --rm -it <id_of_the_last_success_container> bash -il

1. Скопировать файл из контейнера на хост-систему:

        sudo docker container cp <containerId>:/file/path/within/container /host/path/target
        
1. Скопировать файл из хост-системы в контейнер:

        sudo docker container cp /host/path/target <containerId>:/file/path/within/container
        
1. Создать из сушествующего контейнера другой контейнер, в котором запустить нужную команду (полезно, когда ваш контейнер постоянно останавливается, и не возможности выполнить `docker attach`):

        sudo docker container commit CONTAINER_ID temporary_image
        sudo docker container run -it temporary_image /bin/bash

1. Для дополнительных манипуляций с файловой системой контейнера, которые нужно выполнить ДО его запуска, последовательность действий обычно такая:

    1. Создаем контейнер: `sudo docker container create -ti image_name:tag --name container_name /bin/bash`
    2. Выполним нужные действия над файловой системой контейнера: `sudo docker container start container_name /bin/bash`

Ссылки:

- [Best practices for writing Dockerfiles](https://docs.docker.com/engine/articles/dockerfile_best-practices/)
- [Еще одни Dockerfile best practices](http://crosbymichael.com/dockerfile-best-practices.html)
- [Большой Docker FAQ: отвечаем на самые важные вопросы](https://xakep.ru/2015/06/04/docker-faq/)
- [Using Supervisor with Docker - запускаем несколько процессов внутри контейнера](https://docs.docker.com/engine/articles/using_supervisord/)
- [Overview of Docker Compose - Orchestration](https://docs.docker.com/compose/)
- [Как я уменьшил Docker образ на 98.8% при помощи fanotify - интересное в комментах, про образы](http://habrahabr.ru/post/259021/)
- [Gracefully Stopping Docker Containers](https://www.ctl.io/developers/blog/post/gracefully-stopping-docker-containers/)
- [3 ways to build docker images with ansible](https://opensolitude.com/2015/05/26/building-docker-images-with-ansible.html)


## Проксирование почты из контейнера на хост-систему

В контейнере, как правило, не установлен MTA. Поэтому для отправки писем нужно подсоединяться по протоколу SMTP на какой-либо MTA, как правило, на MTA хостовой системы. Для этого этот MTA на хостовой системе нужно настроить на прием соединений с подсети Docker. Например для Postfix - параметр `mynetworks`:

    sudo nano /etc/postfix/main.cf

    mynetworks = 127.0.0.0/8 172.17.0.0/16 10.0.0.0/8 [::ffff:127.0.0.0]/104 [::1]/128

Отлаживать почтовый сервер можно, просматривая его логи:

    sudo tail -f /var/log/mail.log
    
В приложении внутри контейнера, нужно настроить отсылку писем через SMTP-протокол. Пример для Gitlab, файл :

    gitlab_rails['gitlab_email_from'] = 'gitlab@gitlab.example.com'
    gitlab_rails['smtp_enable'] = true
    gitlab_rails['smtp_address'] = "example.com"
    gitlab_rails['smtp_port'] = 25
    gitlab_ci['gitlab_ci_email_from'] = 'gitlab-ci@gitlab.example.com'
    
И запустить переконфигурацию Gitlab:

    gitlab-ctl reconfigure


## Выполняем команды Docker удаленно через сеть (Docker Remote API)

1. Сначала, пробросим сокет по http:

        socat unix-connect:/var/run/docker.sock TCP4-LISTEN:5555
        
2. Затем с другого компьютера, выполним запрос по http:

        curl -X GET http://10.1.20.115:5555/containers/json
        
Ссылки:

- [Docker Remote API](https://docs.docker.com/engine/reference/api/docker_remote_api/)
- [Using socat or netcat to debug unix sockets like telnet for tcp](http://www.ralf-lang.de/2011/11/22/using-socat-to-debug-unix-sockets-like-telnet-for-tcp/)
- [Playing with the sockets: socat and netcat](http://www.geeklab.info/2011/12/playing-with-the-sockets-socat-and-netcat/)
- [netcat to run remote script](http://www.linuxquestions.org/questions/linux-software-2/netcat-to-run-remote-script-4175498097/)


## Веб-интерфейс для Docker

Быстрый старт:

    docker container run -d -p 9000:9000 --privileged -v /var/run/docker.sock:/var/run/docker.sock --name dockerui kevan/dockerui:0.10.1
    
Также, можно настроить прокси веб-сервер, чтобы проксировать запросы с какого-либо поддомена данного сервера на этот контейнер. Т.к. в этом UI нет авторизации вообще, то в целях безопасности нужно настроить nginx на этот хост с **HTTP Basic Auth**, а также в файерволе запретить входящие соединения на порт `9000` со всех ip-адресов, кроме `127.0.0.1`. Вот пример конфигурации для роли [andyceo.nginx](https://galaxy.ansible.com/andyceo/nginx/):

    'dockerui':
      enabled: yes
      listen:
        - '*:443'
      root: /var/www
      name: dockerui.example.com
      auth:
        root: 123qwe
      nginx:
        locations:
          main:
            pattern: '/'
            includes:
              - main
            location: |
              proxy_pass http://127.0.0.1:9000;
              proxy_http_version 1.1;
              proxy_set_header Connection "";
              
Можно установить в виде докер-контейнера из образа [kevan/dockerui](https://hub.docker.com/r/kevan/dockerui/), с помощью Ansible-роли [andyceo.docker](https://galaxy.ansible.com/andyceo/docker/): [Ansible Docker config](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example_containers.yml), [Proxy Nginx virtual host configuration](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example.vhosts.yml).

- [dockerui/dockerui](https://hub.docker.com/r/dockerui/dockerui/) - этот образ был удален, а сам проект [переименован](https://github.com/kevana/not-dockers-ui/issues/200#issuecomment-205634236)! Вместо него в issue github рекомендуют использовать образ одного из разработчиков dockerui [kevan/dockerui](https://hub.docker.com/r/kevan/dockerui/)
- [Github crosbymichael/dockerui](https://github.com/crosbymichael/dockerui)
- [Dockerui with Nginx HTTP Auth](https://github.com/crosbymichael/not-dockers-ui/wiki/Dockerui-with-Nginx-HTTP-Auth)


## Используем файловую систему BTRFS вместе с Docker

- [HOWTO Docker with BTRFS on ubuntu](https://gist.github.com/hayderimran7/6b587827e699ac365e58)
- [Docker and Btrfs in practice](https://docs.docker.com/engine/userguide/storagedriver/btrfs-driver/)


## Использование cron в контейнере на базе alpine

Если у вас есть файл с заданиями cron на хост-системе:

    docker run -it --rm -v tasks.cron:/tasks.cron alpine:3.5 sh -c “crontab /tasks.cron && crond -f -L /dev/stdout”

Использование cron полностью в командной строке:

    docker run -it --rm alpine sh -c echo "30 2 */2 * * your_command_goes_here" | crontab - && crond -f -L /dev/stdout

Подробнее см. источник: [Running cron in Docker the Easy Way](https://medium.com/@allanlei/running-cron-in-docker-the-easy-way-4f779bfa9ca7)


## Статистика

Отобразить список контейнеров с их именами и объемом используемой памяти в байтах:

      docker stats --format "table {{.Name}}\t{{.MemUsage}}"

Список будет постоянно обновляться, по аналогии с командой `watch`.
