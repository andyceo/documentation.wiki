## pass

Первоначальная инициализация, добавление пары паролей и подключение удаленного git-репозитория:

    gpg2 --list-keys
    # ... choose your identity, for example "user <user@example.com>"
    pass init "user <user@example.com>"
    pass git init
    pass insert Devops/servers/root-at-mysql
    pass git remote add origin kexec.com:pass-store
    pass git push -u origin master
    pass generate Devops/servers/another-pass
    pass git push

Добавить уже существующий пароль: `pass insert path/to/password` и ввести его в диалоге

Посмотреть добавленный пароль: `pass show path/to/password`

Не забываем запушить после добавления/изменения паролей: `pass git push`
