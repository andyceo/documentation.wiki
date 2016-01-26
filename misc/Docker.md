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

1. Если создание образа закончилось неудачно, файловую систему в контейнере можно посмотреть, запустив контейнер на основе последнего удачного образа (docker создает промежуточный образ каждый раз, когда выполняет инструкции в Dockerfile):

        sudo docker run --rm -it <id_of_the_last_success_container> bash -il

1. Показать активные контейнеры:

        sudo docker ps

1. Показать все контейнеры:

        sudo docker ps -a

1. Показать образы:

        sudo docker images

1. Запустить контейнер на основе образа andyceo/your_container_name, пробросить порт 80 в контейнере на порт 8082 на хосте и освободить терминал (-d):

        sudo docker run -d -p 8082:80 -t -i --name dokuwiki andyceo/your_container_name

1. Выполнить команду в работающем контейнере:

        sudo docker exec -ti dokuwiki bash -il

1. Посмотреть внешние томы (volumes) контейнера с именем `example`

        sudo docker inspect --format "{{ .Mounts }}" example

1. Найти неиспользуемые (зависшие, dangled, orphaned) volumes:

        sudo docker volume ls -f dangling=true

1. Удалить неиспользуемые volumes:

        sudo docker volume rm $(sudo docker volume ls -qf dangling=true)

    подробнее про управление данными в контейнере: https://docs.docker.com/engine/userguide/dockervolumes/

1. Остановить и удалить контейнер:

        sudo docker rm -f dokuwiki

1. Удалить остановленный контейнер:

        sudo docker rm dokuwiki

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

Ссылки:

- [Best practices for writing Dockerfiles](https://docs.docker.com/engine/articles/dockerfile_best-practices/)
- [Еще одни Dockerfile best practices](http://crosbymichael.com/dockerfile-best-practices.html)
- [Большой Docker FAQ: отвечаем на самые важные вопросы](https://xakep.ru/2015/06/04/docker-faq/)
- [Using Supervisor with Docker - запускаем несколько процессов внутри контейнера](https://docs.docker.com/engine/articles/using_supervisord/)
- [Overview of Docker Compose - Orchestration](https://docs.docker.com/compose/)
- [Как я уменьшил Docker образ на 98.8% при помощи fanotify - интересное в комментах, про образы](http://habrahabr.ru/post/259021/)
