## Установка Redmine через Docker


### Запуск с SQLite3:

    docker run -d --name some-redmine redmine
    
Этот вариант не может использоваться в конфигурации с многими пользователями.


### Запуск с контейнером с MySQL

Сначала запустим контейнер базы данных:

    sudo docker run \
        -d \
        --restart always \
        --name mysql \
        -v /data/mysql:/var/lib/mysql \
        -e MYSQL_ROOT_PASSWORD=secret \ 
        -e MYSQL_DATABASE=redmine \
        mysql:5.5.48
    
или 5.7.12:

    sudo docker run -d \
        --restart always \
        --name mysql \
        -v /data/mysql:/var/lib/mysql \
        -e MYSQL_ROOT_PASSWORD=secret \
        -e MYSQL_DATABASE=redmine \
        mysql:5.7.12
        
Сссылки на образы с MySQL:

- [Official mysql Docker image](https://hub.docker.com/r/library/mysql/)
- [Official phpMyAdmin Docker image](https://hub.docker.com/r/phpmyadmin/phpmyadmin/)

Запустим Redmine:

    sudo docker run \
        -d 
        --name redmine \
        --link mysql:mysql \
        -p 3000:3000 \
        -v /data/redmine/files:/usr/src/redmine/files \
        -e MYSQL_PORT_3306_TCP=3306 \
        -e MYSQL_ENV_MYSQL_USER=redmine \
        -e MYSQL_ENV_MYSQL_PASSWORD=iecuW3ie \
        -e MYSQL_ENV_MYSQL_DATABASE=redmine \
        redmine:3.2.1

Ссылки:

- [Redmine Official Docker Repository](https://hub.docker.com/_/redmine/)


### Установка и запуск с контейнером с MySQL из официального Docker-образа

Можно установить из официального образа [mysql](https://hub.docker.com/_/redmine/), и с помощью Ansible-роли [andyceo.docker](https://galaxy.ansible.com/andyceo/docker/): [Ansible Docker config](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example_containers.yml).
