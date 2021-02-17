## Работа с пакетами - разное

- Показать все пакеты, для которых нет репозитория (не принадлежат ни одному репозиторию):

		sudo aptitude search ~o

- Как обновить пакет Ubuntu-Debian? (т.е. программу):

        sudo aptitude upgrage <имя пакета>

- Как зафиксировать пакет Ubuntu-Debian от обновления?

        sudo aptitude hold <имя пакета>

Заметим, что `aptitude` использует отличный от `apt-get` и `dselect` метод регистрации зафиксированных пакетов. Определить, какие пакеты зафиксированы через `aptitude`, можно с помощью:  

    aptitude search "~ahold"

Если вы хотите проверить, какие пакеты зафиксированы через `apt-get`, используйте

    dpkg --get-selections | grep hold

Источник: http://www.debian.org/releases/stable/mips/release-notes/ch-upgrading.ru.html#package-status

Можно посмотреть, из какого именно источника будет установлен тот или иной пакет:

    sudo apt-cache policy htop


## apt-get

### Управление пакетами

- `apt-get update` – обновить базу пакетов
- `apt-get upgrade` – обновить все пакеты
- `apt-get dist-upgrade` – обновить версию Ubuntu
- `apt-get install pkg` – установить pkg
- `apt-get remove pkg` – удалить pkg
- `apt-get autoremove` – удалить устаревшие пакеты
- `apt-get -f install` – попытаться исправить сломаные пакеты(зависимости)
- `dpkg --configure -a` – попытаться исправить сломаные пакеты(зависимости)
- `dpkg -i pkg.deb` – установить пакет из файла pkg.deb
- файл `/etc/apt/sources.list` – список репозиториев APT
- `grep ^Package: /var/lib/apt/lists/ppa.launchpad.net_*_Packages` - посмотреть список всех пакетов из всех ppa локально
- Посмотреть все установленные ppa:

        #! /bin/sh
        # listppa Script to get all the PPA installed on a system ready to share for reininstall
        for APT in `find /etc/apt/ -name \*.list`; do
            grep -o "^deb http://ppa.launchpad.net/[a-z0-9\-]\+/[a-z0-9\-]\+" $APT | while read ENTRY ; do
                USER=`echo $ENTRY | cut -d/ -f4`
                PPA=`echo $ENTRY | cut -d/ -f5`
                echo sudo apt-add-repository ppa:$USER/$PPA
            done
        done
