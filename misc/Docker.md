## Установка на Ubuntu 14.04

    sudo apt-key adv --keyserver hkp://p80.pool.sks-keyservers.net:80 --recv-keys 58118E89F3A912897C070ADBF76221572C52609D
    sudo mcedit /etc/apt/sources.list.d/docker.list

    # File docker.list should be clear.
    #
    # Add line to the docker.list:
    # deb https://apt.dockerproject.org/repo ubuntu-trusty main

    sudo aptitude update
    sudo aptitude purge lxc-docker

    # Verify that apt is pulling from the right repository
    # apt-cache policy docker-engine

    # Install linux-image-extra to use aufs storage driver.
    sudo aptitude install linux-image-extra-$(uname -r)

    # Finally install docker
    sudo aptitude install docker-engine

    # Start docker daemon
    sudo service docker start

    # Verify docker installed correctly
    # sudo docker run hello-world


Подробно: https://docs.docker.com/engine/installation/ubuntulinux/

## Основные команды

1. Создание образа (image) из Dockerfile:

        sudo docker build -t andyceo/your_container_name .

1. Если создание образа закончилось неудачно, файловую систему в контейнере можно посмотреть, запустив контейнер на основе последнего удачного образа (docker создает промежуточный образ каждый раз, когда выполняет инструкции в Dockerfile), см. раздел **Манипуляции с файловой системой образа и контейнера**:

        sudo docker run --rm -it <id_of_the_last_success_container> bash -il

1. Показать активные контейнеры:

        sudo docker ps

1. Показать все контейнеры:

        sudo docker ps -a

1. Показать все остановленные контейнеры:

        sudo docker ps -a -f status=exited

1. Показать образы:

        sudo docker images

1. Запустить контейнер на основе образа andyceo/your_container_name, пробросить порт 80 в контейнере на порт 8082 на хосте и освободить терминал (-d):

        sudo docker run -d -p 8082:80 -t -i --name dokuwiki andyceo/your_container_name

1. Выполнить команду в работающем контейнере:

        sudo docker exec -ti dokuwiki bash -il

1. Посмотреть внешние томы (volumes) контейнера с именем `example`

        sudo docker inspect --format "{{ .Mounts }}" example
        
    Все volumes для которых не указан путь расположения на хосте (левая часть `/host/path/to/data:/container/to/data`) хранятся в директории `/var/lib/docker/volumes/<хэш volume>/_data/`. Таким образом, можно просто исследовав все директории в `/var/lib/docker/volumes/` и найти необходимый.

1. Найти неиспользуемые (зависшие, dangled, orphaned) volumes:

        sudo docker volume ls -f dangling=true

1. Удалить неиспользуемые volumes:

        sudo docker volume rm $(sudo docker volume ls -qf dangling=true)

    подробнее про управление данными в контейнере: https://docs.docker.com/engine/userguide/dockervolumes/

1. Остановить контейнер:

        sudo docker stop dokuwiki

1. Удалить остановленный контейнер:

        sudo docker rm dokuwiki

1. Остановить и удалить контейнер:

        sudo docker rm -f dokuwiki
        
1. Посмотреть все остановленные контейнеры

        sudo docker ps -f status=exited

1. Удалить все остановленные контейнеры

        sudo docker rm $(sudo docker ps -q -f status=exited)

1. Удалить образ:

        sudo docker rmi dokuwiki

1. Удалить старые, неиспользуемые образы

        sudo docker rmi -f $(sudo docker images | grep "<none>" | awk "{print \$3}")

1. Более дружелюбный `docker ps` (без переноса строк)

        sudo docker ps -q | xargs sudo docker inspect --format '{{printf "%.12s\t%s" .Id .Config.Cmd}}'

    или

        sudo docker ps | less -S
        
1. Остановить/удалить все контейнеры:

        sudo docker stop $(sudo docker ps -q)
        sudo docker rm $(sudo docker ps -q)
        
    Ключ `–q` или `–quiet` заставляет команду `ps` возвращать только идентификаторы контейнеров
    
    Команда `stop` по умолчанию посылает сигнал **SIGTERM** корневому процессу контейнера (PID=1), и если процесс не завершается по таймауту (10 секунд по умолчанию), посылается сигнал **SIGKILL**. Можно контролировать таймаут:
    
        sudo docker stop --time=30 foo
        
    Если вы хотите правильно останавливать контейнеры (разные приложения требуют разных сигналов для корректной остановки), можно почитать [Gracefully Stopping Docker Containers](https://www.ctl.io/developers/blog/post/gracefully-stopping-docker-containers/)
    
1. Посмотреть логи демона Docker в Ubuntu:

        sudo tail -f /var/log/upstart/docker.log

Хорошая шпаргалка по командам Docker: https://github.com/wsargent/docker-cheat-sheet

1. Посмотреть список процессов в контейнере:

        sudo docker top CONTAINER_NAME

    Также, можно выяснить, в каком из контейнеров выполняется процесс с id = 21030:

        for i in `sudo docker ps -q`; do echo $i && sudo docker top $i | grep 21030 -C 10 ; done


## Манипуляции с файловой системой образа и контейнера

1. Если создание образа закончилось неудачно, файловую систему в контейнере можно посмотреть, запустив контейнер на основе последнего удачного образа (docker создает промежуточный образ каждый раз, когда выполняет инструкции в Dockerfile):

        sudo docker run --rm -it <id_of_the_last_success_container> bash -il

1. Скопировать файл из контейнера на хост-систему:

        sudo docker cp <containerId>:/file/path/within/container /host/path/target
        
1. Скопировать файл из хост-системы в контейнер:

        sudo docker cp /host/path/target <containerId>:/file/path/within/container
        
1. Создать из сушествующего контейнера другой контейнер, в котором запустить нужную команду (полезно, когда ваш контейнер постоянно останавливается, и не возможности выполнить `docker attach`):

        sudo docker commit CONTAINER_ID temporary_image
        sudo docker run -it temporary_image /bin/bash

1. Для дополнительных манипуляций с файловой системой контейнера, которые нужно выполнить ДО его запуска, последовательность действий обычно такая:

    1. Создаем контейнер: `sudo docker create -ti image_name:tag --name container_name /bin/bash`
    2. Выполним нужные действия над файловой системой контейнера: `sudo docker start container_name /bin/bash`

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


## Работаем с Docker Hub

- выкачиваем образ:

        sudo docker pull ubuntu:14.04
        
    Выкачивать можно, будучи анонимом.
        
- регистрируемся/заходим на Docker Hub:

        sudo docker login
        
    Это нужно для того, чтобы получить имя пользователя, из-под которого затем будем создавать образы и закачивать их в хаб. Допустим, мы зарегистрировались как `andyceo`.
        
- создаем свой образ:

        sudo docker build andyceo/example:1.0
        
- закачиваем образ в хаб:
         
        sudo docker push andyceo/example:1.0

Ссылки:

- [Build your own images](https://docs.docker.com/engine/userguide/containers/dockerimages/)
- [Store images on Docker Hub](https://docs.docker.com/engine/userguide/containers/dockerrepos/)
- [Sharing images on Docker Hub](http://odewahn.github.io/docker-jumpstart/dockerhub.html)


## Поднимаем свой локальный Docker Hub

1. Запустим его простой командой:

        sudo docker run -d -p 5000:5000 -e REGISTRY_STORAGE_DELETE_ENABLED=true --restart always --name registry registry:2.3.1
        
    Опция `REGISTRY_STORAGE_DELETE_ENABLED=true` нужна для того, чтобы можно было удалять размещенные в репозитории образы. Если эта переменная не передана, то удалять образы будет нельзя. О том, как удалять образы, получить из список и т.п., см. в разделе **Работаем с локальным Docker Hub**.
    
2. Нужно на всех хост-системах, на которых запущен докер, прописать этот репозиторий как незащищенный, чтобы можно было делать pull/push своих образов

        nano /etc/default/docker
    
        DOCKER_OPTS="--insecure-registry example.com:5000 --insecure-registry example.org:5000"
    
    В данном примере, мы позволяем использовать два небезопасных реестра образов: example.com и example.org. Эти домены должны успешно резолвится по DNS, в противном случае надо использовать IP-адреса.
    
3. Перазапустить сервис докера:
 
        service docker restart

    Также, можно заморочиться с сертификатами (см. [Insecure Registry](https://docs.docker.com/registry/insecure/))
    
4. Если вы хотите, чтобы в вашем приватном хабе работал поиск, нужно настроить Search Backend на нем. Подробнее см. на [Search-engine options](https://github.com/docker/docker-registry#search-engine-options)

Также, можно установить с помощью Ansible-роли [andyceo.docker](https://galaxy.ansible.com/andyceo/docker/): [Ansible Docker config](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example_containers.yml).

Еше можно установить фронтэнд для своего реестра из образа [konradkleine/docker-registry-frontend](https://hub.docker.com/r/konradkleine/docker-registry-frontend/), с помощью Ansible-роли [andyceo.docker](https://galaxy.ansible.com/andyceo/docker/): [Ansible Docker config](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example_containers.yml).

Ссылки:

- [Docker Registry](https://docs.docker.com/registry/)
- [Insecure Registry](https://docs.docker.com/registry/insecure/)
- [Official Repository: registry](https://hub.docker.com/_/registry/)
- [Search-engine options](https://github.com/docker/docker-registry#search-engine-options)
- [Deploying a registry server](https://docs.docker.com/registry/deploying/)


### Работаем с локальным Docker Hub

Допустим, у вас есть локально построенный образ `foo:1.0`.

1. Сначала тегируем этот образ так, чтобы он указывал на приватный репозиторий:

        sudo docker tag foo:1.0 example.com:5000/foo:1.0
        
2. Теперь мы можем запушить этот образ в приватный репозиторий:

        sudo docker push example.com:5000/foo:1.0
        
4. Попробуем найти этот образ, напрямую обращаясь к API приватного репозитория:
        
        # выведет список образов
        curl -X GET http://example.com:5000/v2/_catalog
        > {"repositories":["redis","ubuntu"]}
        
        # выведет список тегов для образа ubuntu
        curl -X GET http://example.com:5000/v2/ubuntu/tags/list
        > {"name":"ubuntu","tags":["14.04"]}
        
3. Попробуем найти этот образ с помощью команды `docker search` (для этого вы прежде должны были настроить Search backend в реестре, см. [Search-engine options](https://github.com/docker/docker-registry#search-engine-options)):

        docker search example.com:5000/library

4. Теперь на каком-либо другом сервисе, можно выкачать данный образ из приватного репозитория:

        sudo docker pull example.com:5000/foo:1.0

5. Удалить образ из репозитория по умолчанию нельзя, эта функция все еще в разработке (верно для registry v2.3.0). Но есть workaround, см. его в разделе **Удаление образа из репозитория (workaround)**.

        
#### Удаление образа из репозитория (workaround)

Сначала, удостоверьтесь, что в контейнере реестра лежит следующая переменная: `REGISTRY_STORAGE_DELETE_ENABLED=true`. Далее:

1. Взять манифест образа из реестра `get v2/<repoName>/manifests/<tagName>`:

        curl -i -X GET http://example.com:5000/v2/ubuntu/manifests/1.0
    
    `Docker-Content-Digest` находится в одноименном HTTP заголовке: `response.Header["Docker-Content-Digest"]`.
    
    `layerDigests` находится в ответе: `response.body["fsLayers"]["blobSum"]`

2. Удалим слои FS (`layerDigests`) `delete v2/<repoName>/blobs/<layerDigests>`:
 
        curl -X DELETE http://example.com:5000/v2/ubuntu/blobs/sha256:a3ed95caeb02ffe68cdd9fd84406680ae93d633cb16422d00e8a7c22955b46d4

    И так для каждого слоя, начиная с самого верхнего (последнего).
     
3. Удалим образ (`Docker-Content-Digest`) `delete v2/<repoName>/manifests/<Docker-Content-Digest>`:

        curl -X DELETE http://example.com:5000/v2/ubuntu/manifests/sha256:212cc33ddd6d0dff93f2d1c38a26b605fb80e3c77a79c4813fb207aa4d1a7045

4. Проверим что образ удален, попытавшись загрузить его (`pull`). Ответ от сервера будет таким: `invalid character '<' looking for beginning of value`

Источник: [Delete images (repository + data) from registry](https://github.com/docker/docker-registry/issues/988#issuecomment-175373741)

Для работы с реестром с помощью этого API, можете попробовать этот скрипт: [docker-registry-manager.sh](https://github.com/andyceo/bash_scripts/blob/master/docker/docker-registry-manager.sh)

Для того, чтобы физически удалить ненужные образы, нужно периодически на хост-машине запускать сборщик мусора (это не делается автоматически):

        sudo docker exec registry /bin/registry garbage-collect /etc/docker/registry/config.yml


#### Очистка всего реестра

Для того, чтобы целиком очистить реестр, нужно сделать следующее:

1. Зайти в контейнер реестра:

        sudo docker exec -ti registry bash

2. Зайти в контейнере в папку реестра:

        cd /var/lib/registry/docker/registry/v2/
        
3. Удаляем папки `repositories` и `blobs`:

        rm -rf repositories
        rm -rf blobs

4. Выходим из контейнера

5. Перезапустим контейнер реестра, чтобы сбросился кеш образов:

        sudo docker restart registry
        
Реестр будет обнулен целиком, не будет содержать в себе ни одного образа. После этого, можно будет в реестр закачать нужные образы снова (с нуля). См. скрипт [push2docker_registry.sh](https://github.com/andyceo/bash_scripts/blob/master/push2docker_registry.sh).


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

    docker run -d -p 9000:9000 --privileged -v /var/run/docker.sock:/var/run/docker.sock --name dockerui kevan/dockerui:0.10.1
    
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
