## Установка

Установка руками:

    sudo aptitude install memcached

Также можно установить через Ansible-роль [andyceo.memcached](https://galaxy.ansible.com/andyceo/memcached/).

Можно установить в виде докер-контейнера из образа [Official Repository memcached](https://hub.docker.com/_/memcached/), с помощью Ansible-роли [andyceo.docker](https://galaxy.ansible.com/andyceo/docker/): [Ansible Docker config](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example_containers.yml).


## phpMemcachedAdmin: админка и статистика для memcached

Можно установить в виде докер-контейнера из образа [jacksoncage/phpmemcachedadmin](https://hub.docker.com/r/jacksoncage/phpmemcachedadmin/), с помощью Ansible-роли [andyceo.docker](https://galaxy.ansible.com/andyceo/docker/): [Ansible Docker config](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example_containers.yml), [Proxy Nginx virtual host configuration](https://github.com/andyceo/ansible-role-docker/blob/master/defaults/example.vhosts.yml).


## Полезные ссылки

- http://lzone.de/cheat-sheet/memcached
- http://dev-lab.info/2012/08/%D0%BCemcached-telnet-interface-%D0%BF%D0%BE%D0%B4%D0%BA%D0%BB%D1%8E%D1%87%D0%B5%D0%BD%D0%B8%D0%B5-%D0%BA-memcached-%D1%87%D0%B5%D1%80%D0%B5%D0%B7-telnet/
