====== Linux Ubuntu: команды ======

===== Пользователи и группы =====

Вся информация о пользователях и группах храниться в файлах ''/etc/passwd'', ''/etc/shadow'' и ''/etc/group''.

==== Добавление пользователя ====

=== useradd ===

<code bash>sudo useradd <USERNAME></code>

Данная команда добавляет пользователя, но без дополнительных опций ваш пользователь не будет иметь пароля или домашней директории.

Вы можете использовать опцию ''-d'' для установки домашней директории пользователя. Опция ''-m'' принудительно заставит ''useradd'' создать домашнюю директорию. Мы попробуем создать аккаунт пользователя с этими опциями, и потом используем команду passwd  для установки пароля на данный аккаунт.  В качестве альтернативы вы можете использовать опцию ''-p'' для установки пароля, но я предпочитаю устанавливать пароль используя ''passwd''.

<code bash>
sudo useradd -d /home/testuser -m testuser
sudo passwd testuser
</code>

Подробнее: [[http://guruadmin.ru/page/sozdaem-polzovatelya-v-ubuntu-server|Создаем пользователя в Ubuntu Server]]


=== adduser ===
<code>sudo adduser <USERNAME></code>

Команда ''adduser'' более простая чем команда ''useradd'', так как она спрашивает вас о каждом действии.

Пример:
<code bash>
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
</code>


==== Поменять пользователю пароль: passwd ====
<code>sudo passwd <USERNAME></code>
Подробнее: http://manpages.ubuntu.com/manpages/hardy/ru/man1/passwd.1.html


==== Удалить пользователя: deluser, удалить группу: delgroup ====
http://manpages.ubuntu.com/manpages/hardy/ru/man8/deluser.8.html


==== Список пользователей ====
  * http://www.linuxquestions.org/questions/linux-newbie-8/what-is-the-command-to-list-users-367164/
  * http://ubuntuforums.org/showthread.php?t=243755


==== Добавим пользователя в администраторы ====

=== Для Ubuntu версии ниже 12.04: ===

<code bash>sudo gpasswd -a <user> admin</code>

=== Для ubuntu версии 12.04 и выше: ===

Для уже существующего пользователя: <code bash>sudo usermod -a -G sudo <user></code>
Также можно попробовать: <code bash>sudo adduser <username> sudo</code>

==== Детальная информация о пользователе ====
  * ''id <USERNAME>'': покажет имя пользователя, uid, перечислит все группы и их gid, к которым принадлежит пользователь. Если ''<USERNAME>'' не задан, используется текущий пользователь.<code bash>
$ id andyceo
uid=1000(andyceo) gid=1000(andyceo) группы=1000(andyceo),4(adm),20(dialout),24(cdrom),46(plugdev),111(lpadmin),119(admin),122(sambashare)
</code>
  * ''groups <USERNAME>'': покажет все группы, к которым приписан пользователь. Если ''USERNAME'' не задан, то используется текущий пользователь.<code bash>
$ groups andyceo
andyceo : andyceo adm dialout cdrom plugdev lpadmin admin sambashare
</code>


==== Детальная информация о группе ====
  * ''getent group <GROUPNAME>'': покажет имена пользователей, входящих в группу ''<GROUPNAME>''. Если ''<GROUPNAME>'' не задан, то вывод команды аналогичен выводу ''cat /etc/group''.


===== Файловая система =====

==== Скопировать файлы: cp ====
:!: при копировании сбивается группа у директорий и файлов.


==== Создать символическую ссылку ====
<code bash>ln  -s  <КУДА_УКАЗЫВАЕТ_СИМВОЛИЧЕСКАЯ ССЫЛКА> <ИМЯ_ССЫЛКИ_ЗДЕСЬ></code>
<code bash>ln  -s  /home/intecco/comlibs/scan_modules /home/intecco/hosts/dsm.intecco.ru</code>
**Пример.** Создать символическую ссылку на директорию: <code bash>ln -s ~/hosts/drupal5/files ~/hosts/drupal6/files</code>


==== chmod ====
  * Поставить права 777 на папку или файл: <code bash>sudo chmod ugo+rwx <папка или файл></code>
  * Поставить права 777 на папку или файл, включая поддиректории:<code bash>sudo chmod -R ugo+rwx <папка или файл></code>


==== chown ====
  * Изменить владельца и группу у файла:<code bash>sudo chown <новый владелец>:<новая группа> <папка или файл></code>
  * Изменить только владельца у файла:<code bash>sudo chown <новый владелец> <папка или файл></code>
  * Изменить только группу у файла:<code bash>sudo chown :<новая группа> <папка или файл></code>
  * Изменить только группу у директории рекурсивно (со всеми подкаталогами):<code bash>sudo chown -R :<новая группа> <папка или файл></code>


==== Узнать размер директории: du ====
  * показать размер в килобайтах ''/home'' (выводя размер каждой её поддиректории): <code bash>du /home</code>
  * показать размер в килобайтах и мегабайтах: <code bash>du -h /home</code>
  * покажет только общий размер самой директории, без поддиректорий: <code bash>du -sh /home</code>
  * покажет общий размер директории в КБ, не выводя каждую поддиректорию: <code bash>du -ks /home</code>
  * то же самое, только в МБ: <code bash>du -ksh /home</code>


==== Глобальный поиск и замена в файлах в текущей директории ====
  * <code bash>find -type f -exec sed -i -e 's/search/replace/g' {} \;</code>

**Полезные ссылки:**
  * [[http://mywiki.wooledge.org/BashFAQ#head-fce0b488008648d5f40764d90494d6eac0ab6598|BASH Frequently Asked Questions]]


==== Сравнение файлов ====
  * cmp файл1 файл2 - эта команда остановится, когда найдет первое различие, и выведет его. Если ничего не найдет, просто остановится, дойдя до конца файлов.
  * diff файл1 файл2 - эта команда выведет все различия в файлах. Можно сравнивать папки.
  * md5sum файл1 - напечатает сумму md5 указанного файла
  * md5sum файл2 - напечатает сумму md5 указанного файла, и можно суммы сравнить, вместо сравнения самих файлов.


===== Архивы, упаковка файлов =====

==== tar ====
<code bash>tar -zcf <полный путь + имя файла для создаваемого архива> <полный путь до папки или файла для запаковки></code>
<code bash>tar -zcf /home/intecco/hosts/files.intecco.ru/mbf.tar.gz /home/intecco/hosts/drupal6/sites/michaelbang.net/files</code>
<code bash>tar -zcf /home/intecco/hosts/files.intecco.ru/alex.tar.gz /home/intecco/hosts/drupal6/sites/alex.intecco.ru/files</code>
Много информации по этой команде есть здесь: [[http://www.opennet.ru/docs/RUS/mount/mount08.html|Заархивировать файл]]


===== Работа с пакетами =====


==== Как обновить пакет Ubuntu-Debian? (т.е. программу) ===
<code bash>sudo aptitude upgrage <имя пакета></code>

==== Как зафиксировать пакет Ubuntu-Debian от обновления? ===
<code bash>sudo aptitude hold <имя пакета></code>

Заметим, что ''aptitude'' использует отличный от ''apt-get'' и ''dselect'' метод регистрации зафиксированных пакетов. Определить, какие пакеты зафиксированы через ''aptitude'', можно с помощью 

<code bash>aptitude search "~ahold"</code>

Если вы хотите проверить, какие пакеты зафиксированы через apt-get, используйте

<code bash>dpkg --get-selections | grep hold</code>

Источник: http://www.debian.org/releases/stable/mips/release-notes/ch-upgrading.ru.html#package-status
===== Копирование с одного сервера на другой ====
Ключевые слова: fuse, sshfs, есть монтирование в mc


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


##SVN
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

##Crontab:
<code bash>
19 * * * *      wget --no-check-certificate -t 0 -qO /dev/null 'http://example.com/cron.php' >/dev/null 2>&1
10 * * * *      wget --no-check-certificate -t 0 -qO /dev/null 'http://victory.intecco.ru/cron.php' >/dev/null 2>&1
</code>



Утилита для запуска каких-нибудь программ вместе с системой (автозапуск демонов):
sysv-rc-conf



Утилита htop - продвинутый top. показывает число ядер

##Узнать версию Linux:
- `sudo cat /etc/issue.net`
- `lsb_release -a`
- источник: [Как узнать версию Ubuntu](http://debianadmin.ru/ubuntu_version.html)


















Привилегии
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
Управление X-сервером
sudo /etc/init.d/gdm restart – перезапустить X (GNOME)
sudo /etc/init.d/kdm restart – перезапустить X (KDE)
файл /etc/X11/xorg.conf – конфигурация X
sudo dpkg-reconfigure -phigh xserver-xorg – сбросить конфигурацию X
Ctrl+Alt+Bksp – перезапустить X-сервер
Ctrl+Alt+Fn – переключиться на консоль №n
Ctrl+Alt+F7 – вернуться к X
Управление системными сервисами
start service – запустить service (Upstart)
stop service – остановить service (Upstart)
status service – проверить, запущен ли service (Upstart)
/etc/init.d/service start – запустить service (SysV)
/etc/init.d/service stop – остановить service (SysV)
/etc/init.d/service status – проверить service (SysV)
/etc/init.d/service restart – перезапустить service (SysV)
runlevel – посмотреть текущий runlevel
Управление пакетами
apt-get update – обновить базу пакетов
apt-get upgrade – обновить все пакеты
apt-get dist-upgrade – обновить версию Ubuntu
apt-get install pkg – установить pkg
apt-get remove pkg – удалить pkg
apt-get autoremove – удалить устаревшие пакеты
apt-get -f install – попытаться исправить сломаные пакеты(зависимости)
dpkg –configure -a – попытаться исправить сломаные пакеты(зависимости)
dpkg -i pkg.deb – установить пакет из файла pkg.deb
файл /etc/apt/sources.list – список репозиториев APT
Настройка сетевых подключений
ifconfig – просмотр сетевой информации
iwconfig – просмотр информации беспроводных устройств
sudo iwlist scan – сканировать беспроводные сети
sudo /etc/init.d/networking restart – перезапустить сеть
файл /etc/network/interfaces – файл для ручной настройки сети
ifup interface – поднять interface
ifdown interface – положить interface
Специальные пакеты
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
Управление Фаерволом
ufw enable – включить фаервол
ufw disable – выключить фаервол
ufw default allow – разрешить все подключения
ufw default deny – запретить все подключения
ufw status – текущий статус и правила
ufw allow port – разрешить соединения по порту port
ufw deny port – закрыть port
ufw deny from ip – заблокировать ip адрес
Имена приложений
nautilus – файловый менеджер (GNOME)
dolphin – файловый менеджер (KDE)
krusader —двухпанельный файловый менеджер
konqueror – веб-браузер (KDE)
kate – текстовый редактор (KDE)
gedit – текстовый редактор (GNOME)


==== Разное ====

  * cat drupal_20110317_1337.sql.gz | gunzip | sql
  * sql dump
  * zcat drupal_20110322_1404.sql.gz | less
  * zcat drupal_20110322_1404.sql.gz | head -n 3000 | tail -n 1 | less
  * zcat drupal_20110322_1404.sql.gz | head -n 3000 | tail -n 1
  * head -3000 dump.sql > tt.sql


==== Ссылки ====

  * http://forum.ubuntu.ru/index.php?topic=124998.0
  * http://www.f-notes.info/linux:linux_command
