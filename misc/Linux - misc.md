## Установка Ubuntu Linux 10.10

- Подключить к Интернету, через кабель.
- Обновить сведения о пакетах: *System/Administration/Update Manager*
- Установить `aptitude`, т.к. его нет в Ubuntu 10.10 по умолчанию:

      sudo apt-get install aptitude

- Обновить ядро на серверное, чтобы поддерживал **PAE** - память больше 4Gb: `sudo aptitude install linux-generic-pae` и согласиться притянуть то, что этот пакет потащит. [Подробности](https://help.ubuntu.com/community/EnablingPAE)
- Удалить старые не-PAE пакеты:

      sudo aptitude remove linux-generic linux-image-generic linux-headers-generic

- И если нужно, вручную удалить их из GRUB:

      sudo aptitude remove linux-image-<version number>-generic linux-headers-<version number>-generic
      
- Установить проприетарные драйверы для беспроводного адаптера: *System/Administration/Additional Drivers*
- Почистить систему от старых пакетов:

      sudo aptitude clean

- Обновить язык системы: *System/Administration/Язык системы*
- [Улучшим работу swap](https://help.ubuntu.com/community/SwapFaq#What%20is%20swappiness%20and%20how%20do%20I%20change%20it?)
- Если при установке системы для windows-диска мы забыли проставить точку монтирования, то потом это нужно будет сделать вручную, отредактировав файл `/etc/fstab`. Чтобы не делать этого вручную, можно поставить GUI-оболочку - pysdm:

      sudo aptitude install pysdm
      sudo pysdm

- Можно запустить Keepass 2.x, установив Mono:

      sudo apt-get install mono-devel libmono-winforms2.0-cil
      mono KeePass.exe

  см. http://www.webupd8.org/2010/09/how-to-run-keepass-password-safe-in.html

- Управление обоями:

  - Wally: [Wally - автоматическая смена фона рабочего стола для всех ОС](http://itshaman.ru/it-programmy-dlya-linux/260/wally-avtomaticheskaya-smena-fona-rabochego-stola-dlya-vsekh-os), а также на английском полезно взглянуть: [Automatically Change Desktop Background in Ubuntu 10.10 Maverick Meerkat with Wally](http://www.liberiangeek.net/2010/09/automatically-change-desktop-background-ubuntu-10-10-maverick-meerkat-wally/)
    После установки необходимо добавить теги, по которым программа будет искать картинки на сайтах. 
    Минус: бывает виснет, после длительного использования.
    
  - Wallch - Wallpaper changer. `sudo aptitude install wallch`
  
  - SunLight: динамические обои, [Планета на рабочем столе или динамические обои в Linux](http://itshaman.ru/articles/199/planeta-na-rabochem-stole-ili-danamicheskie-oboi-v-linux)
  
  - XPlanet: похоже на Sunlight. После банальной установки `sudo aptitude install xplanet` ничего не происходит. Подробности [здесь](http://ubuntuforums.org/showthread.php?t=49463).
  
  - Изменяем положение кнопок в заголовке окна в Ubuntu: [1](http://itshaman.ru/articles/163/izmenyaem-polozhenie-knopok-v-zagolovke-okna-v-ubuntu), [2](http://habrahabr.ru/blogs/ubuntu/92927/#comment_3632258)
  - [Skype Call Recorder](http://atdot.ch/scr/), описание можно почитать [здесь](http://itshaman.ru/articles/161/zapis-skype-razgovorov-v-linux).
  - gkrellm для просмотра текущего статуса серверов
  - Если при установке Ubuntu, выбирал "шифрование личного раздела", то конечно, необходимо сделать копию шифровальной фразы (passphrase). Для этого: `ecryptfs-unwrap-passphrase`. Вас спросят пароль от вашего аккаунта: `Passphrase:` и если пароль был введен верно, то покажет вашу passphrase: `your_passphrase` Эту парольную фразу необходимо где-нибудь сохранить, чтобы, если вам придется прочитать содержимое вашей папки где-нибудь за пределами вашей системы, то вы смогли это сделать, и информация не была бы утеряна.
  
  - Контроль температуры в Ubuntu:
  
        sudo apt-get install lm-sensors hddtemp sensors-applet computertemp
        
    Ссылки:
     
    - [Monitor CPU and hard drive temperatures on Ubuntu Linux](http://www.lucidtips.com/2009/06/06/monitor-cpu-and-hard-drive-temperatures-on-ubuntu-linux)
    - [CPU temperature](http://ubuntuforums.org/showthread.php?t=687688&page=2)
  
  - Управление пакетами:
  
      aptitude why rpm
      apt-file + apt-cache rdepends
      apt-cache rdepends rpm | sed -n '3,$p' | xargs -n 1 apt-cache policy
      
    [Источник](http://juick.com/omeh2003/1299587)


## Обновление Ubuntu 16.04 -> 18.04

1. Подключиться к компьютеру, желательно не через SSH - клавиатура и монитор
2. Залогиниться
3. Стать суперпользователем: `sudo su`

4. Запустить мажорное обновление: `do-release-upgrade`. Если делаем все же через SSH, то можно попробовать такую команду: `do-release-upgrade -f DistUpgradeViewNonInteractive`. Параметр  `-f` нужен, чтобы утилита обновления сделала все сама и молча, ни о чем не спрашивая - все ответы проставит автоматически и по умолчанию. Однако так происходит не всегда, и приходится останавливать обновление и поочередно чинить пакеты

5. Ждать пока утилита не закончит. Появится запрос к перезагрузке компьютера
6. Перезагрузиться

7. Проверить работоспособность:
    7.1. можно зайти по SSH
    7.2. нужные диски замонтированы: `df -h`
    7.3. есть интернет: `ping ya.ru`
    7.4. сервисы загружены и все ок: `sudo systemctl status`
    7.5. Docker запущен, работает, в кластере, подняты все прописанные на этом хосте контейнеры: `sudo docker container ps -a`
    7.6. в логе загрузки нет ошибок: `sudo journalctl -b --reverse | grep -i error` и `grep -i fail`
    7.7. systemd отключил ntp, поправить: `sudo timedatectl set-ntp no`, проверить: `timedatectl`.

7. Сделать мега-обновление: `sudo apt update && sudo apt list --upgradable && sudo apt upgrade && sudo apt autoremove && sudo apt autoclean`
8. Если какие-то пакеты могут, но не хотят обновляться: `sudo apt-get dist-upgrade`
9. Натравить ansible с тегами preconf, docker, telegraf чтобы прописались нужные версии репозиториев программ
10. Еще раз сделать мега-обновление
11. Перезагрузка

Полезные ссылки:

- https://wiki.ubuntu.com/BionicBeaver/ReleaseNotes
- https://askubuntu.com/questions/250733/can-i-do-a-silent-or-unattended-release-upgrade
- https://journalxtra.com/linux/desktop-recovery/fix-ubuntu-16-10-upgrade-boot-failure/
- https://askubuntu.com/questions/1021884/no-internet-after-upgrade-from-16-04-to-18-04
- https://askubuntu.com/questions/346678/how-do-i-resume-a-release-upgrade

## Увеличиваем SWAP

Протестировано на Ubuntu 16.04

1. Создадим файл для использования в качестве подкачки:

        sudo fallocate -l 4G /swapfile

2. Убедимся, что файл создан:

        ls -lh /swapfile

3. Ограничим права на чтение/запись только для root:

        sudo chmod 600 /swapfile

4. Проверим что права теперь корректны:

        ls -lh /swapfile

5. Скажем системе что можно использовать файл `/swapfile` в качестве подкачки:

        sudo mkswap /swapfile

6. Включим своппинг в этот файл:

        sudo swapon /swapfile

7. Проверим, что своп расширился:

        sudo swapon -s

8. Если мы хотим, чтобы этот файл постоянно использовался в качестве свопа, нужно прописать это в файле `/etc/fstab`:

        /swapfile   none    swap    sw    0   0


### Меняем размер текущему swap-разделу (LVM)

1. Посмотрим текущую карту разделов диска:

        sudo fdisk -l /dev/sda

2. Проверим, к какой группе LVM относится граничащий со swap раздел:

        sudo pvs

3. Уберем этот раздел из группы:

        sudo pvmove /dev/sda6
        sudo vgreduce virtual-group-name /dev/sda6

  !!! Внимание! Если вашей файловой системе, которая лежит на граничащем разделе, не хватит места после удаления раздела из группы, то сначала нужно изменить (уменьшить) размер файловой системы с помощью команды `resize2fs`! Т.е. последовательность команд будет такой:

        sudo resize2fs -p /dev/vg-your-virtual-group/your-logical-volume 20G
        sudo pvmove /dev/sda6
        sudo vgreduce virtual-group-name /dev/sda6

  где `20G` - новый размер в гигабайтах

4. Уберем этот раздел из-под управления LVM:

        sudo pvremove /dev/sda6

5. Проверим результат:

        sudo pvs
        sudo fdisk -l /dev/sda

6. Отключим старый своп:

        sudo swapoff /dev/sda7

7. Удалим граничащий со swap раздел (свободное место будет использоваться чтобы увеличить раздел подкачки), а также и раздел свопа:

        sudo fdisk /dev/sda

  И далее в ручном режиме.

  Потом, нужно заново создать сначала граничащий со свопом раздел, но уже другого размера (`/dev/sda6`), потом на все оставшееся место создать swap-раздел (`/dev/sda7`). По умолчанию разделы создаются типа `Linux filesystem`, для свопа нужно тип поменять на `Linux swap`. Для граничащего раздела `/dev/sda6` тип менять не надо, это позже сделает сам LVM, когда мы добавим этот физический том к LVM.

8. Добавим граничащий со swap раздел `/dev/sda6` обратно в LVM и в ту группу где он раньше был:

        sudo pvcreate /dev/sda6
        sudo vgextend virtual-group-name /dev/sda6

9. Отформатируем своп-раздел:

        sudo mkswap /dev/sda7

10. Задействуем новый своп-раздел:

        sudo swapon /dev/sda7

11. Удостоверимся, что раздел задействован:

        sudo swapon -s

12. Узнаем UUID свежесозданного раздела:

        sudo blkid

13. Изменим ID раздела свопа в файле `/etc/fstab`:

        sudo mcedit /etc/fstab

14. Отключим своп-файл:

        sudo swapoff /swapfile

15. Перезагрузим машину:

        sudo reboot

Хорошая статья на тему свопа: [How To Add Swap on Ubuntu 14.04](https://www.digitalocean.com/community/tutorials/how-to-add-swap-on-ubuntu-14-04)


### Активируем zram (бывший compcache) для быстрого сжатого свопа в оперативной памяти

В Ubuntu 16.04 достаточно установить пакет `zram-config` и перезагрузить компьютер:

    sudo apt install zram-config
    sudo reboot

--------------------------------

Устанавливаем нужные модули:
##Защита от DDOS
- На уровне Apache:  `sudo apt-get install libapache2-mod-evasive` Модуль включится, затем нужно будет сделать след. настройки в apache2:

        # added by andyceo
        # tuning mod_evasive module
        <IfModule mod_evasive20.c>
            DOSHashTableSize 3097
            DOSPageCount 2
            DOSSiteCount 20
            DOSPageInterval 1
            DOSSiteInterval 1
            DOSBlockingPeriod 30
            DOSEmailNotify andyceo@yandex.ru
        </IfModule>

полезные ссылки:  
http://www.lissyara.su/?id=1602  
http://dd0s.blogspot.com/2008/03/flood-ddos-http-moddosevasive.html  
http://blog.mironovs.com/2009/01/zashhita-ot-legkoj-flood-i-ddos-ataki-po-http-protokolu-ispolzuya-mod_dosevasive/  
http://www.linuxcenter.ru/lib/articles/networking/apache_secure.phtml  


### APF

1. Качнуть скрипт: `wget http://www.rfxn.com/downloads/apf-current.tar.gz` (можно почитать саму страницу: http://www.rfxn.com/projects/advanced-policy-firewall/)
2. Установить:

        cd ~
        wget http://www.r-fx.ca/downloads/apf-current.tar.gz
        tar -xvf ./apf-current.tar.gz
        cd apf-9.6-5 - заменить версию на свою!
        sudo ./install.sh

3. затем:

        cd ~
        удалить apf-9.6-5 - заменить версию на свою!
        запустить скрипт:
        apf -s

4. Разершить протокол SSH


Ссылки:

* источник: http://adminco.org/2008/11/firewall-dlya-hosting-servera
* Полезная ссылка по APF: [Advanced Policy Firewall (APF)](http://www.scriptinstallation.in/apf.html)

## Установить imap для Atrium

- `sudo aptitude install php5-imap`
- Далее, в файле php.ini проверим, чтобы IMAP загрузился нормально:

<code>
; install APC
extension=apc.so

; install IMAP (for Atrium)
extension=imap.so
</code>

- Затем, перезапускаем веб-сервер: `sudo /etc/init.d/apache2 restart`
- Некоторые утверждают, что на этом этапе - все. Но можно было внести еще настройки:
<code>
[imap]

IMAP c-Client Version => 2004
SSL Support => enabled
Kerberos Support => enabled
</code>

- Источник: http://drupalhigh.onsugar.com/2188455

##Мониторинг дисков HDD S.M.A.R.T.
- Ставим пакет утилит: `sudo apt-get install smartmontools`  
- Посмотреть SMART - статистику: `sudo smartctl --all /dev/hda`





# Баги и проблемы

Отсутствует иконка скайпа в панелях Unity. Решение:

```bash
gsettings get com.canonical.Unity.Panel systray-whitelist
# ['JavaEmbeddedFrame', 'Wine', 'scp-dbus-service', 'Update-notifier'] добавьте Skype:
gsettings set com.canonical.Unity.Panel systray-whitelist "['JavaEmbeddedFrame', 'Wine', 'scp-dbus-service', 'Update-notifier', 'Skype']"
nohup unity --replace &
# или рестарт сеанса
```

Источники:
- http://ubuntuforums.org/showthread.php?t=1861843
- http://korenkov.info/ubuntu-1110-skype-notification-icon


# Стандартная установка Ubuntu 12.04 #

## Установка через стандартный установщик ##

1. Язык установки - English
1. Страна, территория или зона: other
1. Европа
1. Россия
1. United States:en_US.UTF-8
1. Detect Keyboard: no
1. Country of origin keyboard: Russian
1. Keyboard layout: Russian
1. Keyboard toggling method: Alt+Shift


# Установка Ubuntu Desktop 12.04 #

* http://superuser.com/questions/228657/which-linux-filesystem-works-best-with-ssd
* https://sites.google.com/site/easylinuxtipsproject/ssd#TOC-Avoid-quick-wear:-reduce-write-actions
* https://help.ubuntu.com/12.04/serverguide/advanced-installation.html
* https://help.ubuntu.com/community/UbuntuDesktopLVM#Install_lvm2_onto_your_new_Ubuntu_Install

Для моего утрабука:

* http://ubuntuforums.org/showthread.php?t=2071242
* http://ubuntuforums.org/showthread.php?t=2111354

3. swap: `/etc/sysctl.conf`

```
#!conf

vm.swappiness=1
vm.vfs_cache_pressure=50
```

Установка драйверов: `sudo aptitude install linux-backports-modules-cw-3.5-precise-generic`

## Установка Ubuntu 13.04 на ультрабук DNS ##

1. Создать загрузочную флешку с Ubuntu 13.04
2. Поставить в Bios загрузку “только UEFI”
3. Загрузиться с флешки. Если при загрузке появляется выбор, как зарузиться с флешки (EFI или Legacy) - то это значит, что п.2 не выполнен. Можно загрузиться через UEFI, выполнив загрузку с помощью EFI “Try Ubuntu”
4. Открыть gparted и разметить диски (см. картинки)
5. Открыть терминал и разметить диски с lvm

        #!bash

        sudo pvcreate /dev/sda1
        sudo pvcreate /dev/sdb3
        sudo vgcreate hddlvg /dev/sda1
        sudo vgcreate ssdlvg /dev/sdb3
        sudo lvcreate -L 1G -n lvswap hddlvg
        sudo lvcreate -l 100%FREE -n lvrootfs ssdlvg
        sudo lvcreate -L 100G -n lvhome hddlvg
        sudo lvcreate -L 100G -n lvvar hddlvg

6. Установить систему, используя штатный графический установщик, не забыв правильно прописать точки монтирования для `/`, `/home`, `/var`, `swap`, небольшой раздел для `BIOS` и загрузочную запись.

## Обновление Ubuntu 13.04 на ультрабуке DNS до Ubuntu 14.04 LTS ##

1. Штатно обновляем систему
2. Затем убираем одно fail-сообщение при загрузке (boot.log) - Samba стартует дважды (подробнее см. [здесь](http://askubuntu.com/questions/455418/samba-started-twice-on-boot-up-after-upgrade-to-14-04)):

        echo manual | sudo tee /etc/init/samba-ad-dc.override


## Настройка ПО ##

1. Установить etckeeper и git и настроить etckeeper (тут)
2. Произвести тонкий тюнинг настроек:
    1. fstab: ext4 и параметры: defaults,noatime,nodiratime,discard,errors=remount-ro - для всех разделов на ssd-дисках
    2. /etc/rc.local добавить строчку до exit 0: echo deadline > /sys/block/sdb/queue/scheduler - для всех ssd-дисков
    3. убрать заставку при загрузке ubuntu и сделать меню видимым:
        1. sudo nano /etc/default/grub
        2. закомментировать все что с HIDDEN
        3. убрать splash
        4. GRUB_TIMEOUT=1
        5. sudo update-grub
3. Установить все программы, не требующие настройки (тут)
4. Установить Dropbox (тут)
5. Установить Google Chrome
6. Установить Skype через Центр приложений
7. Установил Steam из менеджера приложений
8. Включить поддержку команды TRIM (это уже поддерживается в Ubuntu 14.04: 
    1. указать параметр `discard` у разделов `ext4` в `/etc/fstab`
    2. запланировать работу через планировщик `cron`: `sudo nano /etc/cron.daily/trim`

            #!/bin/sh
            LOG=/var/log/trim.log
            echo "*** $(date -R) ***" >> $LOG
            fstrim -v / >> $LOG
            fstrim -v /home >> $LOG

    3. Вместо пункта 2) можно периодически запускать `sudo fstrim -v /`



# Установка сервера

## Порядок установки
* Заказать KVM в техподдержке
* Затем, через KVM установить Ubuntu 12.04 Server стандартным установщиком (см. [Типичная установка Ubuntu 12.04 на сервер](Ubuntu Installation). Язык системы везде выбирал как English, раскладку клавиатуры - русскую.


## Комментарий перед установкой

Самая сложная часть - это первоначальная настройка сети при установке и разбиение дисков для использования `RAID-1`. Также, не выбирайте шифрование домашней папки - это повлияет на вход по `ssh` по ключу, а также и просто на то, что файлы внутри шифрованной домашней директории, будут недоступными до тех пор, пока вы не залогинитесь на сервер - а логинится придется через пароль. Забегая вперед, можно конечно хранить ключи в одном файле в `/etc/ssh/authorized_keys`, но раздельно для пользователей - безопасней и гибче. Если же надо что-то хранить в зашифрованном виде, то для этого можно создать отдельную папку и монтировать ее с файловой системой `Ecryptfs`.

После этого, настройка сервера становится тривиальной - установить и настроить нужный софт и наслаждаться.


## Настройка сети при установке

Настройку сети надо было производить вручную. После применения этих параметров, `cat /etc/network/interfaces` выдает следующее:

```
#!bash

andyceo@hyperion:~$ cat /etc/network/interfaces
# This file describes the network interfaces available on your system
# and how to activate them. For more information, see interfaces(5).

# The loopback network interface
auto lo
iface lo inet loopback

# The primary network interface
auto eth0
iface eth0 inet static
 address 46.165.205.79
 netmask 255.255.255.192
 network 46.165.205.64
 broadcast 46.165.205.127
 gateway 46.165.205.126
 # dns-* options are implemented by the resolvconf package, if installed
 dns-nameservers 178.162.151.41 217.20.116.1 217.20.115.1 8.8.8.8 8.8.4.4
 dns-search leaseweb.com
andyceo@hyperion:~$
```

```
#!bash

andyceo@hyperion:~$ cat /etc/hostname
hyperion
andyceo@hyperion:~$
```

```
#!bash

andyceo@hyperion:~$ hostname
hyperion
andyceo@hyperion:~$
```

```
#!bash

andyceo@hyperion:~$ cat /etc/hosts
127.0.0.1 localhost
46.165.205.79 hyperion.leaseweb.com hyperion

# The following lines are desirable for IPv6 capable hosts
::1     ip6-localhost ip6-loopback
fe00::0 ip6-localnet
ff00::0 ip6-mcastprefix
ff02::1 ip6-allnodes
ff02::2 ip6-allrouters
andyceo@hyperion:~$
```

При настройке нового сервака можно/нужно использовать аналогичные параметры (имею в виду собственно сетевые параметры, а также `hostname`, домен сервера и т.д.). Когда я запросил параметры сети, поддержка дала мне одни параметры, а когда я устанавливал операционку через админку - другие. Вот письмо от поддержки:

```
#!bash

Main IP:
IP: 46.165.205.79
network: 46.165.205.64
netmask: 255.255.255.192
gateway: 46.165.205.126
broadcast: 46.165.205.127

As DNS servers you can use:
DNS1: 217.20.115.1
DNS2: 217.20.116.1

The network details for your additional IPs are the same as for the main
IP: 46.165.205.105 / 46.165.205.106
network: 46.165.205.64
netmask: 255.255.255.192
gateway: 46.165.205.126
broadcast: 46.165.205.127

Please note that you only need to set the gateway once, unless you
do use VServers on your server. If you simply use your additional
IPs on the same OS, then you only need to set one gateway, the one
for the main IP. Setting more than one gateway can lead to the server
being unreachable.
```

После установки ОС из админки:

```
#!bash

andyceo@hyperion:~$ cat /etc/network/interfaces
auto eth0
iface eth0 inet static
address 46.165.205.79
netmask 255.255.255.192
network 46.165.205.69
broadcast 46.165.205.126
dns-nameservers 178.162.151.41 217.20.116.1 217.20.115.1
dns-search leaseweb.com
andyceo@hyperion:~$
```

```
#!bash

andyceo@hyperion:~$ cat /etc/hostname
hyperion
andyceo@hyperion:~$
```

```
#!bash

andyceo@hyperion:~$ cat /etc/hosts
127.0.0.1 localhost
46.165.205.79 hyperion.leaseweb.com hyperion
andyceo@hyperion:~$
```

В админке в [разделе Manage сервера при конфигурации IP-адресов](https://secure.leaseweb.de/en/serverhostings/126679/ips) в качестве адресов `Reverse Lookup` надо задать `hyperion.leaseweb.com`.

Полезной ссылкой при настройке сети является: [Настройка сети вручную](http://help.ubuntu.ru/wiki/%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0_%D1%81%D0%B5%D1%82%D0%B8_%D0%B2%D1%80%D1%83%D1%87%D0%BD%D1%83%D1%8E)

Добавляем несколько IP на тот же сетевой интерфейс: [Настройка сети вручную: FAQ по сетям](http://help.ubuntu.ru/wiki/%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B0_%D1%81%D0%B5%D1%82%D0%B8_%D0%B2%D1%80%D1%83%D1%87%D0%BD%D1%83%D1%8E#faq_%D0%BF%D0%BE_%D1%81%D0%B5%D1%82%D1%8F%D0%BC), ищем на этой странице "Как присвоить два IP-адреса одной сетевой карте?"

Для прописывания статического IP в системе, правим файл `/etc/network/interfaces`:

```
#!bash


iface eth0 inet static
address 192.168.12.222
netmask 255.255.255.0
gateway 192.168.12.1
dns-search vseinstrumenti.ru
dns-nameservers 192.168.12.250 192.168.12.251
# dns-nameservers 195.94.224.4 195.94.224.3
auto eth0
```


## Настройка Raid-1 при установке

Разбиение дисков на разделы и создание `RAID-1` очень подробно и понятно описано здесь: [Расширенная установка](http://help.ubuntu.ru/wiki/%D1%80%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE_%D0%BF%D0%BE_ubuntu_server/%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B0/%D1%80%D0%B0%D1%81%D1%88%D0%B8%D1%80%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B0). Я делал полностью по нему.

Также из полезных ссылках на ту же тему я бы заметил:

* http://linux-beginner.ru/ubuntu-on-raid1/
* http://interface31.ru/tech_it/2011/10/ubuntu-server-administrirovanie-programmnogo-raid.html
* http://habrahabr.ru/post/145585/

Состояние массива в работающей системе можно посмотреть командой: `cat /proc/mdstat`


## Создание приватного ssh-ключа

Для текущего пользователя, из-под которого будет производиться вся работа (не `root`), мы должны создать приватный ssh-ключ. Этот ключ будет именно для данного пользователя именно на данном сервере.

```bash
ssh-keygen -t rsa -C "andyceo@yandex.ru"
```

Не забудьте записать `passphrase` и ключ в ваше хранилище паролей и ключей (`Keepass`)!


## Установка и настройка прикладного ПО общего назначения

1. **[Dropbox](https://github.com/andyceo/documentation/wiki/Dropbox)**. Сначала мы устанавливаем и настраиваем Dropbox, чтобы синхронизировать различные настройки пользователя - это нужно, чтобы потом все команды выполнялись раскрашенными, появились все нужные алиасы и настройки. После установки и настройки по статье, нужно доделать следующие вещи:

    1. Добавим почти все папки в игнор-лист (все, кроме `Dropbox/home`):

            ./dropbox.py exclude add Dropbox/2Delete Dropbox/Apps Dropbox/Backups Dropbox/Books Dropbox/Business "Dropbox/Camera Uploads" Dropbox/Develop Dropbox/Documentation Dropbox/Documents Dropbox/Photos Dropbox/Public Dropbox/SavedGames Dropbox/Shared Dropbox/Torrents Dropbox/Work "Dropbox/Linux Programs" "Dropbox/Windows Programs"

    2. После того, как Dropbox окончательно синхронизируется (т.е. когда `./dropbox.py status` выдаст `Idle`), нужно создать симлинки из моей папки `Dropbox/home` на соответствующие файлы и папки в своей домашней директории `~`, а также удалить этот скрипт `dropbox.py`, т.к. в папке `Dropbox/home` он уже есть, и его можно вызывать просто: `dropbox`.

3. **[etckeeper](https://github.com/andyceo/documentation/wiki/etckeeper)**. Устанавливаем etckeeper (эта программа нужна для сохранения всех настроек папки /etc):

        sudo aptitude install etckeeper

    Затем настраиваем etckeeper в соответствии с [этой инструкцией](https://github.com/andyceo/documentation/wiki/etckeeper).

7. **whoopsie**. В Ubuntu 12.04 как в серверной, так и в десктопной редакции есть пакет `whoopsie`. Он собирает и отсылает информацию о различных падениях. Можно его просто удалить: `sudo aptitude purge whoopsie`

    Полезные ссылки:

    * http://askubuntu.com/questions/135540/what-is-the-whoopsie-process-and-how-can-i-remove-it
    * http://blog.retep.org/2012/07/05/whoopsie-how-to-disable-it-on-ubuntu-12-04-or-mint-13/

8. **monit**. [Настройка мониторинга: monit](wiki/Monit) [cacti | munin]

9. **cacti**. Настройка мониторинга: cacti

    @todo: написать про установку и настройку monit-сервера и, возможно, cacti или munin.

11. **AwStats**. Настройка анализатора логов AwStats

    Для анализа логов также можно использовать консольные утилиты apachetop, visitors, wtop (нет в репозитории), etc.

    Установим `AwStats`: `sudo aptitude install awstats`.

    Для каждого хоста, для которого нужна статистика, делаем:

        cp /etc/awstats/awstats.conf /etc/awstats/awstats.yourdomain.ext.conf

    Затем делаем следующие изменения в этом файле `nano /etc/awstats/awstats.yourdomain.ext.conf`

        LogFile="/var/log/apache2/access.log"

        SiteDomain="yourdomain.ext"
        HostAliases="localhost 127.0.0.1 yourdomain.ext"

    Генерируем первоначальную статистику: /usr/lib/cgi-bin/awstats.pl -config=yourdomain.ext -update

    @todo - решить вопрос с кронтабом и конфигурацией apache2

    Полезные ссылки:

    * http://debianworld.ru/articles/ustanovka-i-nastrojka-awstats-v-debian-lenny-50/
    * http://debianworld.ru/articles/ustanovka-i-nastrojka-awstats-v-debian-lenny-50-2/
    * http://debianworld.ru/articles/nastrojka-awstats-dlya-generacii-statistiki-po-dnyam/
    * https://help.ubuntu.com/community/AWStats


## Установка программ для работы mlb, с базой данных Oracle под Ubuntu 11.04

  - понадобятся следующие пакеты:

        sudo aptitude install alien python-dev libaio-dev

    `python-dev` является виртуальным пакетом и под Ubuntu 11.04 указывает на `python2.7-dev`
    Также потребуется утилита `cx-oracle` из `Python Packages index` (`pypi`), но чтобы ее поставить, нам необходимо произвести все следующие действия.

  - [Скачать Oracle Instant Client](http://www.oracle.com/technetwork/database/features/instant-client/index-097480.html?ssSourceSiteId=ocomen): на странице выбрать свою архитектуру, например, **Instant Client for Linux x86-64**, затем скачать следующие rpm-пакеты:
    * oracle-instantclient11.2-basic-11.2.0.2.0.x86_64.rpm (58,296,106 bytes) (cksum - 2478810042) - это **Instant Client Package - Basic** *(могут быть различия в номере версии, выбирайте последнюю)*
    * oracle-instantclient11.2-devel-11.2.0.2.0.x86_64.rpm (608,014 bytes) (cksum - 2458530753) - это **Instant Client Package - SDK** *(могут быть различия в номере версии, выбирайте последнюю)*
    
  - затем, с помощью утилиты alien конвертировать rpm-пакеты в deb-пакеты:

        sudo alien --scripts oracle-instantclient*.rpm

    (нужно быть в папке, где лежат скачанные rpm-пакеты)
    
  - установить deb-пакеты. При установке может возникнуть предупреждение, в котором будет сказано, что пакеты плохого качества, обычно это бывает из-за некорректно проставленной почты. Игнорировать предупреждение и поставить пакеты.
  
  - далее, необходимо настроить переменную окружения `ORACLE_HOME`, которая будет указывать на папку с установленными пакетами Instant Client'а. Для начала, посмотрим информацию об установленных пакетах:

        dpkg -L oracle-instantclient11.2-basic
        dpkg -L oracle-instantclient11.2-devel

    В случае 64-битной системы, нас будет интересовать папка наподобие `/usr/lib/oracle/11.2/client64`. Нужно задать переменную `ORACLE_HOME=/usr/lib/oracle/11.2/client64`, так, чтобы она была видна и из-под текущего пользователя, и из под `root`. Для этого нужно:
    
    * создать файл в `/etc/profile.d`:

            cd /etc/profile.d
            touch oraclesucks.sh
            cat oraclesucks.sh
            export ORACLE_HOME=/usr/lib/oracle/11.2/client64

    * в файле `/etc/sudoers` прописать сохранение переменной `ORACLE_HOME` при выполнении команды `sudo` директивой `env_keep`:

            sudo visudo
              Defaults env_keep = "ORACLE_HOME PATH"

  - далее, нужно прописать настройки доступа к базам данных, к которым планируется доступ через **Oracle Instant Client**:
  
    * создать папку в $ORACLE_HOME:

            mkdir -p network/admin/

    * положить туда файл `tsnames.ora`:

            network/admin/tsnames.ora

      файл следующего содержания:

            YOURNAME1 =
              (DESCRIPTION =
                (ADDRESS_LIST =
                  (ADDRESS = (PROTOCOL = TCP) (HOST = xxx.xxx.xxx.xxx) (PORT = 1521))
                )
                (CONNECT_DATA =
                  (SID = YOURNAME1)
                  (SERVICE_NAME = YOURNAME1)
                  (SERVER = DEDICATED)
                )
              )
            
            YOURNAME2 =
              (DESCRIPTION =
                (ADDRESS_LIST =
                  (ADDRESS = (PROTOCOL = TCP) (HOST = yyy.yyy.yyy.yyy) (PORT = 1521))
                )
                (CONNECT_DATA =
                  (SID = YOURNAME2)
                  (SERVICE_NAME = YOURNAME2)
                  (SERVER = DEDICATED)
                )
              )

  - поставить пакет `cx-Oracle`, для работы Python с Oracle:

        sudo pip install cx-Oracle

    Должно все успешно скомпилироваться, и можно запускать mlb.
    
  - после установки, возможно, придется вручную прописывать пути до некоторых оракловых библиотек. Для этого надо добавить файлы с описанием путей в `/etc/ld.so.conf.d/`:
  
        cd /etc/ld.so.conf.d/
        touch oraclesucks.conf
        cat oraclesucks.conf
          /usr/lib/oracle/11.2/client64/lib

Посмотреть текущий реестр динамических библиотек: `ldconfig -p`
