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
