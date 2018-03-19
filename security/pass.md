## pass

Первоначальная инициализация, добавление пары паролей и подключение удаленного git-репозитория:

    gpg2 --list-keys
    pass init "andyceo <andyceo@yandex.ru>"
    pass git init
    pass insert Devops/servers/root-at-mysql
    pass git remote add origin kexec.com:pass-store
    pass git push -u origin master
    pass generate Devops/servers/another-pass
    pass git push

