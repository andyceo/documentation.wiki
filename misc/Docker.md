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
        
    Все volumes для которых не указан путь расположения на хосте (левая часть `/host/path/to/data:/container/to/data`) хранятся в директории `/var/lib/docker/volumes/<хэш volume>/_data/`. Таким образом, можно просто исследовав все директории в `/var/lib/docker/volumes/` и найти необходимый.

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
        
1. Остановить/удалить все контейнеры:

        sudo docker stop $(sudo docker ps -q) 
        sudo docker rm $(sudo docker ps -q)
        
    Ключ `–q` или `–quiet` заставляет команду `ps` возвращать только идентификаторы контейнеров
    
    Команда `stop` по умолчанию посылает сигнал **SIGTERM** корневому процессу контейнера (PID=1), и если процесс не завершается по таймауту (10 секунд по умолчанию), посылается сигнал **SIGKILL**. Можно контролировать таймаут:
    
        sudo docker stop --time=30 foo
        
    Если вы хотите правильно останавливать контейнеры (разные приложения требуют разных сигналов для корректной остановки), можно почитать [Gracefully Stopping Docker Containers](https://www.ctl.io/developers/blog/post/gracefully-stopping-docker-containers/)
    
1. Посмотреть логи демона Docker в Ubuntu:

        sudo tail -f /var/log/upstart/docker.log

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
    
В приложении внутри контейнера, нужно настроить отсылку писем через SMTP-протокол. Пример для Gitlab:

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

        sudo docker run -d -p 5000:5000 --restart always --name registry registry:2.3.0
    
2. Нужно на всех хост-системах, на которых запущен докер, прописать этот репозиторий как незащищенный, чтобы можно было делать pull/push своих образов

        nano /etc/default/docker
    
        DOCKER_OPTS="--insecure-registry example.com:5000 --insecure-registry example.org:5000"
    
    В данном примере, мы позволяем использовать два небезопасных реестра образов: example.com и example.org. Эти домены должны успешно резолвится по DNS, в противном случае надо использовать IP-адреса.
    
3. Перазапустить сервис докера:
 
        service docker restart

    Также, можно заморочиться с сертификатами (см. [Insecure Registry](https://docs.docker.com/registry/insecure/))


### Работаем с локальным Docker Hub

1. Допустим, у вас есть локально построенный образ `foo:1.0`.

        sudo docker tag foo:1.0 example.com:5000/foo:1.0
        sudo docker push example.com:5000/foo:1.0
         
- [Docker Registry](https://docs.docker.com/registry/)
- [Insecure Registry](https://docs.docker.com/registry/insecure/)
- [Official Repository: registry](https://hub.docker.com/_/registry/)
