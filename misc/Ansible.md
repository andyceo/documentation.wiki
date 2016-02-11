## Настройка

Заменить в файле конфигурации ansible:

hash_behaviour = merge


## Разработка своих модулей

Подробно описана в многочисленных туториалах. Важно! Чтобы файлик модуля был без расширения `.py`, т.е. имя файла должно в точности соответствовать имени модуля, иначе Ansible не поймет.

Ссылки:

- [Developing Modules](http://docs.ansible.com/ansible/developing_modules.html)
- [dmidecode - пример простейшего модуля](https://github.com/rishabhdas/dmidecode-ansible/blob/master/library/dmidecode.py)


## Работа с Docker

- [3 ways to build docker images with ansible](https://opensolitude.com/2015/05/26/building-docker-images-with-ansible.html)
- [docker - manage docker containers](http://docs.ansible.com/ansible/docker_module.html)
- [docker_image - manage docker images](http://docs.ansible.com/ansible/docker_image_module.html)
- [docker_login - Manage Docker registry logins](http://docs.ansible.com/ansible/docker_login_module.html)
