## Установка Dropbox в Ubuntu: графический интерфейс

Просто зайти на страницу https://www.dropbox.com/downloading?os=lnx и следовать инструкциям.


## Установка Dropbox в Ubuntu: командная строка, без X-ов

1. Установить пакет `python-gpgme` - это зависимость для проприетарного демона Dropbox:
    ```bash
    sudo aptitude install python-gpgme
    ```
2. Скачать скрипт управления Дропбоксом и сделать его исполняемым:
    ```bash
    wget -O dropbox.py https://www.dropbox.com/download?dl=packages/dropbox.py
    chmod +x dropbox.py
    ```
3. Выкачаем демон Дропбокса следующей командой:
    ```bash
    ./dropbox.py start -i
    ```
4. Теперь остановим демон, т.к. его надо запустить из терминала:
    ```bash
    ./dropbox.py stop
    ```
5. Запустим Dropbox из терминала.
    ```bash
    ~/.dropbox-dist/dropboxd
    ```
    Dropbox будет печатать ссылку и просить перейти на нее, чтобы подтвердить подключение этого компьютера к вашему аккаунту Dropbox. Вот как это выглядит:
    ```bash
    andyceo@hyperion:~$ ~/.dropbox-dist/dropboxd
    This client is not linked to any account...
    Please visit https://www.dropbox.com/cli_link?host_id=fa0b584227ccf79514d221916f7d5a46 to link this machine.
    This client is not linked to any account...
    Please visit https://www.dropbox.com/cli_link?host_id=fa0b584227ccf79514d221916f7d5a46 to link this machine.
    This client is not linked to any account...
    Please visit https://www.dropbox.com/cli_link?host_id=fa0b584227ccf79514d221916f7d5a46 to link this machine.
    This client is not linked to any account...
    Please visit https://www.dropbox.com/cli_link?host_id=fa0b584227ccf79514d221916f7d5a46 to link this machine.
    This client is not linked to any account...
    Please visit https://www.dropbox.com/cli_link?host_id=fa0b584227ccf79514d221916f7d5a46 to link this machine.
    Client successfully linked, Welcome Andrey!
    ^C
    andyceo@hyperion:~$ ./dropbox.py status
    Dropbox isn't running!
    ```
6. Переходим в браузере по указанной ссылке `https://www.dropbox.com/cli_link?host_id=fa0b584227ccf79514d221916f7d5a46`, если надо - входим в аккаунт, подсоединяем компьютер к Dropbox.
7. После выполнения п.6, Dropbox начнет скачивать файлы. В этот момент, надо нажать `Ctrl+C`, чтобы прервать его, задать `Selective Sync` и запустить уже нормальной командой, чтобы освободить терминал.
8. Запустим Dropbox “нормальной командой” (через скрипт `dropbox.py`): `./dropbox.py start`


### Автозапуск дропбокса после перезагрузки

@todo


### Дополнительные ссылки
* Инструкция [здесь](http://wiki.dropbox.com/TipsAndTricks/TextBasedLinuxInstall)
* [Не нашел, как сделать Selective Sync?](http://forums.dropbox.com/topic.php?id=20966)


## Обновление Dropbox в Ubuntu: графический интерфейс

**Тестировалось на Ubuntu 10.10 Desktop**

С версии 1.1.35 Dropbox умеет обновляться сам - и плагин для Nautilus, и проприетарный демон. Чтобы проприетарный демон обновился, необходимо перезагрузить Dropbox (выйти и войти снова). Плагин для Nautilus мог обновляться самостоятельно и раньше, т.к. это обычный deb-пакет из репозитория Dropbox. Если хотите обновить демона самостоятельно, следуйте нижеприведенным инструкциям.

```bash
dropbox stop
dropbox status # Should report "not running"
rm -r ~/.dropbox-dist/
dropbox start -i
```

После этого, dropbox-nautilus скажет, что для работы надо скачать проприетарного демона, и скачает новый.

**Источник:** http://forums.dropbox.com/topic.php?id=29063