## Пользователи и группы

Вся информация о пользователях и группах храниться в файлах `/etc/passwd`, `/etc/shadow` и `/etc/group`.

### Добавление пользователя

**useradd** - неинтерактивная команда

    sudo useradd <USERNAME>

Данная команда добавляет пользователя, но без дополнительных опций ваш пользователь не будет иметь пароля или домашней директории.

Вы можете использовать опцию `-d` для установки домашней директории пользователя. Опция `-m` принудительно заставит `useradd` создать домашнюю директорию. Мы попробуем создать аккаунт пользователя с этими опциями, и потом используем команду `passwd` для установки пароля на данный аккаунт.  В качестве альтернативы вы можете использовать опцию `-p` для установки пароля, но я предпочитаю устанавливать пароль используя `passwd`.

    sudo useradd -d /home/testuser -m testuser
    sudo passwd testuser

Подробнее: [Создаем пользователя в Ubuntu Server](http://guruadmin.ru/page/sozdaem-polzovatelya-v-ubuntu-server)


**adduser** - интерактивная

    sudo adduser <USERNAME>

Команда `adduser` более простая чем команда `useradd`, так как она спрашивает вас о каждом действии.

Пример:

    geek@ubuntuServ:/etc/skel$ sudo adduser thegeek
        Password:
        Adding user `thegeek'…
        Adding new group `thegeek' (1004).
        Adding new user `thegeek' (1004) with group `thegeek'.
        Creating home directory `/home/thegeek'.
        Copying files from `/etc/skel'
        Enter new UNIX password:
        Retype new UNIX password:
        No password supplied
        Enter new UNIX password:
        Retype new UNIX password:
        passwd: password updated successfully
        Changing the user information for thegeek
        Enter the new value, or press ENTER for the default
        Full Name []: The Geek
        Room Number []: 0
        Work Phone []: 555-1212
        Home Phone []: 555-1212
        Other []:
        Is the information correct? [y/N] y

### Смена пароля: passwd

    sudo passwd <USERNAME>
    
Подробнее: http://manpages.ubuntu.com/manpages/hardy/ru/man1/passwd.1.html

### Удаление пользователя: deluser; удаление группы: delgroup

http://manpages.ubuntu.com/manpages/hardy/ru/man8/deluser.8.html

### Список пользователей

w, users, last, vipw, who, finger

### Добавление пользователя в администраторы

#### Для Ubuntu версии ниже 12.04

Для уже существующего пользователя: `sudo usermod -a -G sudo <user>`

Также можно попробовать: `sudo adduser <username> sudo`

### Детальная информация о пользователе

* `id <USERNAME>`: покажет имя пользователя, uid, перечислит все группы и их gid, к которым принадлежит пользователь. Если `<USERNAME>` не задан, используется текущий пользователь. Пример: `id andyceo`
* `groups <USERNAME>`: покажет все группы, к которым приписан пользователь. Если `USERNAME` не задан, то используется текущий пользователь. Пример: `groups andyceo`

### Детальная информация о группе

* `getent group <GROUPNAME>`: покажет имена пользователей, входящих в группу `<GROUPNAME>`. Если `<GROUPNAME>` не задан, то вывод команды аналогичен выводу `cat /etc/group`.

### Сменить оболочку (shell) пользователя

    sudo chsh -s /bin/bash <username>

Если терминал "шалит", и при нажатии на кнопки-стрелочки "вверх", "вниз" вместо листинга по истории команд, печатаются непонятные символы вроде `^[[A`, `^[[B`, `^[[C` или `^[[D`, нужно сменить его на `bash` (потому что сейчас, скорее всего, он на `sh`). Подробнее см. [Arrow keys, tab-complete not working](https://askubuntu.com/questions/325807/arrow-keys-tab-complete-not-working)    

## Файловая система

* **cp** - скопировать файлы

    при копировании сбивается группа у директорий и файлов.

* **ln** - создать символическую ссылку
        
        ln -s <SOURCE> <ИМЯ_ССЫЛКИ_ЗДЕСЬ>
        
        ln -s ~/hosts/drupal5/files ~/hosts/drupal6/files
    
    создает символическую ссылку на директорию

* **chmod** - права на папку или файл
    * Поставить права 777 на папку или файл: `sudo chmod ugo+rwx <папка или файл>`
    * Поставить права 777 на папку или файл, включая поддиректории: `sudo chmod -R ugo+rwx <папка или файл>`

* **chown** - владелец/группа файла или папки 
    * Изменить владельца и группу у файла: `sudo chown <новый владелец>:<новая группа> <папка или файл>`
    * Изменить только владельца у файла:`sudo chown <новый владелец> <папка или файл>`
    * Изменить только группу у файла: `sudo chown :<новая группа> <папка или файл>`
    * Изменить только группу у директории рекурсивно (со всеми подкаталогами): `sudo chown -R :<новая группа> <папка или файл>`

* **du** - узнать размер директории
    * показать размер в килобайтах `/home` (выводя размер каждой её поддиректории): `du /home`
    * показать размер в килобайтах и мегабайтах: `du -h /home`
    * покажет только общий размер самой директории, без поддиректорий: `du -sh /home`
    * покажет общий размер директории в КБ, не выводя каждую поддиректорию: `du -ks /home`
    * то же самое, только в МБ: `du -ksh /home`
    
* **stat** - вывод информации о файле (структура POSIX stat).

* **hd** или **hexdump** - вывод файла в шестнадцатиричном виде.

### Поиск файлов, в том числе по содержимому

* **find** - глобальный поиск и замена в файлах в текущей директории

    find -type f -exec sed -i -e 's/search/replace/g' {} \;

* **grep** - поиск файлов по маске и содержимому

**Полезные ссылки:**

  * [BASH Frequently Asked Questions](http://mywiki.wooledge.org/BashFAQ#head-fce0b488008648d5f40764d90494d6eac0ab6598)


### Сравнение файлов

* **cmp файл1 файл2** - эта команда остановится, когда найдет первое различие, и выведет его. Если ничего не найдет, просто остановится, дойдя до конца файлов.
* **diff файл1 файл2** - эта команда выведет все различия в файлах. Можно сравнивать папки. `diff -u file1 file2 | tig` покажет различия в формате `git diff`. Также, см. `colordiff`:

        sudo apt-get install colordiff
        cp /etc/colordiffrc ~/.colordiffrc
        nano ~/.colordiffrc
        
        # be more git-like:
        plain=off
        newtext=darkgreen
        oldtext=darkred
        diffstuff=darkcyan
        
        # compare two files
        colordiff -u file1 file2
        
        # recursively compare paths
        colordiff -ruN path1 path2
        
* **md5sum файл1** - напечатает сумму md5 указанного файла
* **md5sum файл2** - напечатает сумму md5 указанного файла, и можно суммы сравнить, вместо сравнения самих файлов.


### Архивы, упаковка файлов

* **tar**

        tar -zcf <полный путь + имя файла для создаваемого архива> <полный путь до папки или файла для запаковки>
        tar -zcf /home/intecco/hosts/files.intecco.ru/mbf.tar.gz /home/intecco/hosts/drupal6/sites/michaelbang.net/files
        tar -zcf /home/intecco/hosts/files.intecco.ru/alex.tar.gz /home/intecco/hosts/drupal6/sites/alex.intecco.ru/files
    
Много информации по этой команде есть здесь: [Заархивировать файл](http://www.opennet.ru/docs/RUS/mount/mount08.html)

* **gzip, gunzip**

### Ссылки

* [типы файлов](http://help.ubuntu.ru/manual/%D1%82%D0%B8%D0%BF%D1%8B_%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2)


## Запуск скрипта в режиме демона

Нужно отключить `stdin`, `stdout`, и `stderr`, и заставить игнорировать сигнал `SIGHUP`:

    nohup ./myscript 0<&- &>/dev/null &
    
Или, логируя весь вывод:

    nohup ./myscript 0<&- &> my.admin.log.file &
    
Ссылки:

- [Best way to make a shell script daemon?](http://stackoverflow.com/questions/3430330/best-way-to-make-a-shell-script-daemon)
- [Run bash script as daemon](http://stackoverflow.com/questions/19233529/run-bash-script-as-daemon)

Также интересные разъяснения по поводу того, чем отличаются `nohup`, `command &` и `nohup <command> & disown`:

- [Differences between “<command> & disown” and “nohup <command> & disown”](https://askubuntu.com/questions/611968/differences-between-command-disown-and-nohup-command-disown)
- [Difference between nohup, disown and &](https://unix.stackexchange.com/questions/3886/difference-between-nohup-disown-and)
- [What's the difference between nohup and ampersand](https://stackoverflow.com/questions/15595374/whats-the-difference-between-nohup-and-ampersand)
- [How can I detach a process from a bash script?](https://unix.stackexchange.com/questions/269805/how-can-i-detach-a-process-from-a-bash-script)

И просто о том, как оставить процессы запущенными после окончания SSH-сессии:

- [How to keep processes running after ending ssh session?](https://askubuntu.com/questions/8653/how-to-keep-processes-running-after-ending-ssh-session)
- [How to execute a command in screen and detach?](https://superuser.com/questions/454907/how-to-execute-a-command-in-screen-and-detach)


## Системные логи текущего и предыдущих сеансов (dmesg)

**Ubuntu 16.04** и любая система с `journalctl`.

- `dmesg`: вывести сообщения ядра (текущий сеанс)
- `demsg -T`: вывести сообщения ядра с пометкой времени в виде обычной даты/времени
- `journalctl -o short-precise -k`: текущий сеанс
- `journalctl -o short-precise -k -b -1`: последняя загрузка
- `journalctl -o short-precise -k -b -2`: две загрузки назад
- `journalctl --list-boot`: список сеансов (загрузок), для которых есть логи

Параметры для `journalctl`:

    -k = dmesg
    -b boot_number = How many reboots ago 0, -1, -1, etc.
    -o short-precise = dmesg -T

Также есть `-o short` и `-o short-iso` которые выведут время в виде даты и даты-времени в ISO формате, соответственно.

Ссылки:

- [How to read dmesg from previous session? (dmesg.0)](https://unix.stackexchange.com/questions/181067/how-to-read-dmesg-from-previous-session-dmesg-0)
- [How to find previous boot log after Ubuntu 16.04 restarts?](https://askubuntu.com/questions/765315/how-to-find-previous-boot-log-after-ubuntu-16-04-restarts)


## Копирование с одного сервера на другой

Ключевые слова: `fuse`, `sshfs`, есть монтирование в mc, `scp`


===== Перенос системы с другого сервера ====
  * <code bash>sudo tar c * | ssh andyceo@178.162.247.30 'cat > ubuntu804running.tar' && echo OK</code>
  * <code bash>sudo dd if=/dev/hda1 | ssh andyceo@178.162.247.30 'cat > ubuntu804rescuehda1.dd' && echo OK</code>


===== Узнать версию ядра и что за Linux =====
<code bash>
$ uname -r
2.6.31-20-generic
</code>

<code bash>
$ uname -a
Linux yuriy 2.6.31-20-generic #58-Ubuntu SMP Fri Mar 12 05:23:09 UTC 2010 i686 GNU/Linux
</code>

**Ссылки:** http://pingvinus.ru/note/ubuntu-kernel-version


===== Удаление старых ядер в Ubuntu =====
==== Посмотреть текущее ядро ====

<code bash>uname -r</code>

==== Вывод всех ядер ====

<code bash>dpkg -l | grep linux-image</code>

<code bash>
user@84-16-230-159:~$ dpkg -l | grep linux-image
ii  linux-image-2.6.24-16-server          2.6.24-16.30                Linux kernel image for version 2.6.24 on x86
ii  linux-image-2.6.24-19-server          2.6.24-19.41                Linux kernel image for version 2.6.24 on x86
ii  linux-image-2.6.24-23-server          2.6.24-23.52                Linux kernel image for version 2.6.24 on x86
ii  linux-image-2.6.24-24-server          2.6.24-24.57                Linux kernel image for version 2.6.24 on x86
</code>

Получается, надо удалить старое ''linux-image-2.6.24-16-server'' и т.д.

  * :!: Очень полезная справка по выводу команды ''dpkg -l'': [[http://www.it-simple.ru/?p=5554|Коды пакетов при выводе dpkg -l]]
  * :!: Автоматическое удаление старых ядер: http://habrahabr.ru/blogs/ubuntu/116336/
==== Удаление ядер ====

<code bash>sudo su -c 'apt-get remove -f linux-image-2.6.24-16-server&&update-grub'</code>

или же команда 

<code bash>sudo su -c 'apt-get autoremove linux-image-2.6.28-11-generic&&update-grub'</code>


Также можно удалить их через синаптик, набрав в поиске фильтр по названию ''linux-image''


После удаления старого ядра, у меня при ''sudo apt-get upgrade'' Ubuntu хотел удалить модули от старого ядра:

<code bash>
...
FATAL: Could not open '/boot/System.map-2.6.24-16-server': No such file or directory
...
</code>

Нужно просто создать ему нужные файлы и директории: http://ubuntuforums.org/showthread.php?t=831658

==== Удаление старых ядер одной командой ====

<code bash>sudo aptitude purge ~ilinux-.*-\[0-9\]\(\!`uname -r | sed 's/-generic//'`\)</code>

===== Как узнать версию установленной библиотеки =====
<code bash>dpkg -s zlib1g</code>


===== Drupal =====
__Для работы с CVS необходимо быть в директории на уровень выше той директории, где находится движок.__ Т.е.: 

###Извлечение/обновление Drupal из CVS
НАПИСАТЬ!!!!!

###Извлечение/обновление отдельного файла дистрибутива Drupal из CVS
cvs -z6 -d:pserver:anonymous:anonymous@cvs.drupal.org:/cvs/drupal co -r DRUPAL-6-13 -d drupal6/includes drupal/includes/form.inc

###Обновить/извлечь модуль:
cvs -z6 -d:pserver:anonymous:anonymous@cvs.drupal.org:/cvs/drupal-contrib checkout -r DRUPAL-6--1-17 -d devel contributions/modules/devel

cvs -z6 -d:pserver:anonymous:anonymous@cvs.drupal.org:/cvs/drupal-contrib checkout -r DRUPAL-6--1-2 -d site_map contributions/modules/site_map

cvs -z6 -d:pserver:anonymous:anonymous@cvs.drupal.org:/cvs/drupal-contrib checkout -r DRUPAL-6--1-10 -d print contributions/modules/print

cvs -z6 -d:pserver:anonymous:anonymous@cvs.drupal.org:/cvs/drupal-contrib checkout -r DRUPAL-6--1-4 -d aes contributions/modules/aes

cvs -z6 -d:pserver:anonymous:anonymous@cvs.drupal.org:/cvs/drupal-contrib checkout -r DRUPAL-6--2 -d backup_migrate contributions/modules/backup_migrate

cvs -z6 -d:pserver:anonymous:anonymous@cvs.drupal.org:/cvs/drupal-contrib checkout -r DRUPAL-6--1 -d check_heavy_ui contributions/modules/check_heavy_ui

cvs -z6 -d:pserver:anonymous:anonymous@cvs.drupal.org:/cvs/drupal-contrib checkout -r DRUPAL-6--1 -d fckeditor contributions/modules/fckeditor

cvs -z6 -d:pserver:anonymous:anonymous@cvs.drupal.org:/cvs/drupal-contrib checkout -r DRUPAL-6--2-8 -d webform contributions/modules/webform

cvs -z6 -d:pserver:anonymous:anonymous@cvs.drupal.org:/cvs/drupal-contrib checkout -r DRUPAL-6--1-6 -d scheduler contributions/modules/scheduler





###Создать запись cron:
05 * * * *  wget --no-check-certificate -t 0 -qO /dev/null 'http://elides.intecco.ru/cron.php' >/dev/null 2>&1


## SVN
Поставить svn, добавить пользователя в svn, формат файла доступа для svn - http://www.lissyara.su/?id=1669
Добавить пользователя в SVN:
  - Поправить файл доступа svn.
  - Дать ему логин-пароль.

Запускаем svnserve
svnserve.exe --daemon --root диск:\путь\к\папке\с\хранилищами

Настройка svnserve
файл conf/svnserve.conf:

[general]
anon-access = none
auth-access = write
password-db = userfile

## Crontab:
<code bash>
19 * * * *      wget --no-check-certificate -t 0 -qO /dev/null 'http://example.com/cron.php' >/dev/null 2>&1
10 * * * *      wget --no-check-certificate -t 0 -qO /dev/null 'http://victory.intecco.ru/cron.php' >/dev/null 2>&1
</code>



Утилита для запуска каких-нибудь программ вместе с системой (автозапуск демонов):
`sysv-rc-conf`



Утилита htop - продвинутый top. показывает число ядер

## Узнать версию Linux:
- `sudo cat /etc/issue.net`
- `lsb_release -a`
- источник: [Как узнать версию Ubuntu](http://debianadmin.ru/ubuntu_version.html) 













## Разное


### Привилегии

sudo command – запустить command с правами root
sudo su – открыть командную строку с правами root
sudo su user – открыть коммандную строку с правами user
sudo -k – забыть пароль sudo
gksudo command – графический диалог sudo (GNOME)
kdesudo command – графический диалог sudo (KDE)
sudo visudo – редактировать /etc/sudoers
gksudo nautilus – файловый менеджер с правами root (GNOME)
kdesudo konqueror – файловый менеджер с правами root (KDE)
passwd – сменить Ваш пароль


### Управление X-сервером

sudo /etc/init.d/gdm restart – перезапустить X (GNOME)
sudo /etc/init.d/kdm restart – перезапустить X (KDE)
файл /etc/X11/xorg.conf – конфигурация X
sudo dpkg-reconfigure -phigh xserver-xorg – сбросить конфигурацию X
Ctrl+Alt+Bksp – перезапустить X-сервер
Ctrl+Alt+Fn – переключиться на консоль №n
Ctrl+Alt+F7 – вернуться к X


### Управление системными сервисами

start service – запустить service (Upstart)
stop service – остановить service (Upstart)
status service – проверить, запущен ли service (Upstart)
/etc/init.d/service start – запустить service (SysV)
/etc/init.d/service stop – остановить service (SysV)
/etc/init.d/service status – проверить service (SysV)
/etc/init.d/service restart – перезапустить service (SysV)
runlevel – посмотреть текущий runlevel


### Управление пакетами

- `apt-get update` – обновить базу пакетов
- `apt-get upgrade` – обновить все пакеты
- `apt-get dist-upgrade` – обновить версию Ubuntu
- `apt-get install pkg` – установить pkg
- `apt-get remove pkg` – удалить pkg
- `apt-get autoremove` – удалить устаревшие пакеты
- `apt-get -f install` – попытаться исправить сломаные пакеты(зависимости)
- `dpkg –configure -a` – попытаться исправить сломаные пакеты(зависимости)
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

### Работа с пакетами - разное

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

### Настройка сетевых подключений

ifconfig – просмотр сетевой информации
iwconfig – просмотр информации беспроводных устройств
sudo iwlist scan – сканировать беспроводные сети
sudo /etc/init.d/networking restart – перезапустить сеть
файл /etc/network/interfaces – файл для ручной настройки сети
ifup interface – поднять interface
ifdown interface – положить interface


### Специальные пакеты

ubuntu-desktop – стандартная среда Ubuntu
kubuntu-desktop – рабочий стол KDE
xubuntu-desktop – рабочий стол XFCE
ubuntu-minimal – основные утилиты Ubuntu
ubuntu-standard – стандартные утилиты Ubuntu
ubuntu-restricted-extras – не свободные, но полезные пакеты
kubuntu-restricted-extras – несвободные пакеты для kubuntu
xubuntu-restricted-extras – несвободные пакеты для xubuntu
build-essential – пакеты, необходимые для сборки программ
linux-image-generic – последнее generic ядро
linux-headers-generic – последние хедеры ядра


### Управление Фаерволом

ufw enable – включить фаервол
ufw disable – выключить фаервол
ufw default allow – разрешить все подключения
ufw default deny – запретить все подключения
ufw status – текущий статус и правила
ufw allow port – разрешить соединения по порту port
ufw deny port – закрыть port
ufw deny from ip – заблокировать ip адрес

### Имена приложений

nautilus – файловый менеджер (GNOME)
dolphin – файловый менеджер (KDE)
krusader —двухпанельный файловый менеджер
konqueror – веб-браузер (KDE)
kate – текстовый редактор (KDE)
gedit – текстовый редактор (GNOME)


## Разное про архивы

* cat drupal_20110317_1337.sql.gz | gunzip | sql
* sql dump
* zcat drupal_20110322_1404.sql.gz | less
* zcat drupal_20110322_1404.sql.gz | head -n 3000 | tail -n 1 | less
* zcat drupal_20110322_1404.sql.gz | head -n 3000 | tail -n 1
* head -3000 dump.sql > tt.sql


## Перенаправление стандартного вывода и ошибок

В Linux (и других ОС) 2 основных потока вывода: `stdout` и `stderr`. Сообщения об ошибках печатаются в `stderr`, обычные сообщения - в `stdout`. Можно перенаправлять эти потоки следующим образом:

1. Перенаправить `stdout` в один файл, а `stderr` в другой: `command > out 2>error`

2. Перенаправить `stderr` в `stdout` (`&1`), а потом перенаправить `stdout` в файл: `command >out 2>&1`

3. Перенаправить оба в файл: `command &> out`

4. Перенаправить только ошибки в файл: `command 2> out`

Везде в вышеперечисленных примерах файл сначала очищается (оператор `>`). Чтобы дополнить файл, вместо очистки, нужно использовать оператор `>>`. Однако, поскольку `bash` выполняет редиректы слева направо, можно использовать следующий паттерн:

    command >>out 2>&1

А начиная с Bash версии 4 можно использовать: `command &>> outfile` (непереносимый способ).

## Ссылки

* http://forum.ubuntu.ru/index.php?topic=124998.0
* http://www.f-notes.info/linux:linux_command
