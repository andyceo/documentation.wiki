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


## Работа с Vault (безопасно храним пароли в репозитории)

- В корне ansible-репозитория создадим файл с мастер-паролем (ключем) для Vault, с помощью которого мы будем шифровать файлы:

        touch .vault_pass.txt
        cat .vault_pass.txt # 123qwe - ваш пароль

- Добавим этот файл в `.gitignore`, чтобы случайно не закоммитить мастер-пароль в репозиторий:

        echo '.vault_pass.txt' >> .gitignore

- Добавим файл `.vault_pass.txt` в файл `ansible.cfg`, чтобы не нужно было каждый раз при запуске плейбука вводить мастер-пароль для Vault:

        echo 'vault_password_file = .vault_pass.txt' >> ansible.cfg

- Разделим файл с переменными хоста (`host_vars/hostname`) на два файла в одноименной директории:
        
        mv host_vars/hostname host_vars/hostname_vars
        mkdir host_vars/hostname
        mv host_vars/hostname_vars host_vars/hostname/vars
        touch host_vars/hostname/vault

- Выберем переменные для переноса в vault и перенесем их в файл `host_vars/hostname/vault` с префиксом `vault`, т.е. если переменная в файле `host_vars/hostname/vars` называется так: `ansible_password: 123qwe`, то нужно объявить в файле `host_vars/hostname/vault` переменную `vault_ansible_password: 123qwe`, а в файле `host_vars/hostname/vars` сослаться на переменную из `host_vars/hostname/vault`:

        cat host_vars/hostname/vars
        
        # --
        #
        # ansible_password: "{{ vault_ansible_password }}"
        #
        
        cat host_vars/hostname/vault
        
        # ---
        #
        # vault_ansible_password: 123qwe
        #

- Шифруем файл с секретными паролями:

        ansible-vault encrypt host_vars/hostname/vault
        
- Коммитим все изменения в ваш ansible-репозиторий:

        git add .
        git commit -m "Encrypt sensitive hostname vars with Vault"

- Просмотр файла:

        ansible-vault view foo.yml

- Редактирование файла:

        ansible-vault edit foo.yml

Ссылки:

- [Vault](http://docs.ansible.com/ansible/playbooks_vault.html)
- [Variables and Vaults](http://docs.ansible.com/ansible/playbooks_best_practices.html#best-practices-for-variables-and-vaults)
- [Working with ansible-vault](https://gist.github.com/tristanfisher/e5a306144a637dc739e7)


## Разное

- Отпинговать все известные хосты:

        ansible all -i hosts -m ping

- [Ansible: Conditional role dependencies (September 10, 2015)](http://edunham.net/2015/09/10/ansible_conditional_role_dependencies.html)
