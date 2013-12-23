# PHP в Ubuntu #


**Протестировано в Ubuntu 8.04, Ubuntu 10.04, работает везде нормально, если не указано иное.**


## Установка ##

    sudo aptitude install libphp-adodb libapache2-mod-php5 php-pear php5 php5-cli php5-common php5-curl php5-dev php5-gd php5-mcrypt php5-mysql php5-snmp


## Настройка ##

В файле `/etc/php5/apache2` нужно поправить следующие настройки:

    ; We use 85 sec here, because on nginx proxy we wait 90 sec.
    max_execution_time = 85    
    memory_limit = 256M    
    session.gc_probability = 1


## Библиотеки ##

:!: **Протестировано в Ubuntu 8.04, Ubuntu 10.04**

В этом разделе, мы поставим и настроим необходимые для работы Drupal и других скриптов, библиотеки PHP.

  * mcrypt


    sudo aptitude install php5-mcrypt
    sudo /etc/init.d/apache2 restart



## Опкодеры (opcode), акселераторы PHP ##

### APC ###

    sudo aptitude install php-apc

Настройки (содержимое файла `/etc/php5/conf.d/apc.ini`):

    extension=apc.so
    apc.enabled=1
    apc.cache_by_default = 1
    apc.stat = 0
    apc.shm_size=128M
    apc.shm_segments=1
    apc.gc_ttl=3600
    apc.ttl=0
    apc.user_ttl = 0
    apc.num_files_hint=1024
    apc.enable_cli=0
    apc.file_update_protection=2
    apc.optimization=2
    apc.rfc1867 = 0
    apc.slam_defense = 0
    apc.write_lock = 1


Тест: `ab -n 50 -c 1 -d http://mystats.com/hlstats.php`

Источник: [Ускорение Apache/PHP с помощью APC](http://hlmod.ru/forum/veb-tehnologii/338-uskorenie-apache-php-s-pomoshu-apc.html)

### eaccelerator ###

:!: **Протестировано в Ubuntu 10.04.**

Полезные ссылки:

  - http://blog.thehippo.de/2009/08/server/eaccelerator-on-ubuntu/
  - http://forum.ubuntu.ru/index.php?topic=42354.msg853633#msg853633

Значит, ставим все так, как указано по ссылке 1.

  * Подготовим систему для компиляции PHP-расширения:
  
        sudo apt-get install build-essential php5-dev

  * Выберем папку для процесса сборки. Я использую папку `/usr/local/src/`. Перейдем в нее:
  
        cd /usr/local/src/

  * Возьмем исходники с сайта eAccelerator:

        wget http://bart.eaccelerator.net/source/0.9.6.1/eaccelerator-0.9.6.1.zip

  * Извлечем файлы и удалим архив:

        unzip eaccelerator-0.9.6.1.zip && rm eaccelerator-0.9.6.1.zip

  * Войдем в папку:

        cd eaccelerator-0.9.6.1

  * Подготовить как новое PHP-расширение и компиляцию:
  
        sudo phpize
        sudo ./configure --enable-eaccelerator=shared

    После этого мы увидим такое сообщение:

        ----------------------------------------------------------------------
        Libraries have been installed in:
           /usr/local/src/eaccelerator-0.9.6.1/modules
        
        If you ever happen to want to link against installed libraries
        in a given directory, LIBDIR, you must either use libtool, and
        specify the full pathname of the library, or use the `-LLIBDIR'
        flag during linking and do at least one of the following:
           - add LIBDIR to the `LD_LIBRARY_PATH' environment variable
             during execution
           - add LIBDIR to the `LD_RUN_PATH' environment variable
             during linking
           - use the `-Wl,-rpath -Wl,LIBDIR' linker flag
           - have your system administrator add LIBDIR to `/etc/ld.so.conf'
        
        See any operating system documentation about shared libraries for
        more information, such as the ld(1) and ld.so(8) manual pages.
        ----------------------------------------------------------------------
        
        Build complete.
        Don't forget to run 'make test'.

  * Скомпилируем и установим:

        sudo make
        sudo make install

    Должны увидеть ответ:

        Installing shared extensions:     /usr/lib/php5/20090626/

:!:Если производится перекомпиляция (например, обновился `php` или сам `eaccelerator`), то перед командой `make` необходимо сделать команду `sudo make clean`.

  * Настройки:

        zend_extension                  = "/usr/lib/php5/20090626/eaccelerator.so"
        eaccelerator.shm_size           = "0"
        eaccelerator.cache_dir          = "/var/cache/eaccelerator"
        eaccelerator.enable             = "1"
        eaccelerator.optimizer          = "1"
        eaccelerator.check_mtime        = "1"
        eaccelerator.debug              = "0"
        eaccelerator.filter             = ""
        eaccelerator.shm_max            = "0"
        eaccelerator.shm_ttl            = "0"
        eaccelerator.shm_prune_period   = "0"
        eaccelerator.shm_only           = "0"
        eaccelerator.compress           = "1"
        eaccelerator.compress_level     = "7"
        eaccelerator.allowed_admin_path = "/var/www/eaccelerator"

**Особенности установки eaccelerator:**

  - Надо отредактировать файл `php.ini` в директории `/etc/php5/conf.d` (создать его, если не существует), для внесения настроек.
  - Надо создать папки для `eaccelerator` и дать им соответствующие права и сменить пользователя:

        mkdir /var/cache/eaccelerator && chown www-data.www-data /var/cache/eaccelerator

  - А также можно воспользоваться стандартным файлом `eaccelerator.ini`, скопировав его в `/etc/php5/conf.d`, и отредактировав под свои нужды.

**Удаление eaccelerator:**

  - Просто удалить файл `/etc/php5/conf.d/eaccelerator.ini` ИЛИ закомментировать строчку: `extension='eaccelerator.so'` и перезапустить `apache`: `sudo service apache2 restart`.


## Устанавливаем корректные GD-библиотеки для Ubuntu 8.04 ##

:!: **Тестировалось только под Ubuntu 8.04! Данный раздел нужен только для системы Ubuntu 8.04! В системе Ubuntu 10.04 GD-библиотеки скомпилированы нормально, в этих действиях на этой системе смысла нет.**

  - Установить PGP-ключ для новых репозиториев, откуда будем качать GD-библиотеку:

        gpg --keyserver keys.gnupg.net --recv-key 89DF5277
        gpg -a --export 89DF5277 | sudo apt-key add -

  - Удалить старую библиотеку вместе с настройками, если она есть: 

        sudo apt-get --purge remove php5-gd

  - Добавить две строчки в файл `/etc/apt/sources.list`:

        deb http://packages.dotdeb.org stable all
        deb-src http://packages.dotdeb.org stable all

  - Обновить репозитории:

        sudo aptitude update

  - Установить GD-библиотеку:

        sudo aptitude install php5-gd

  - Отвечать "Да" когда Убунта хочет обновить сопутствующие пакеты:

        user@84-16-230-159:~$ sudo aptitude install php5-gd
        Reading package lists... Done
        Building dependency tree
        Reading state information... Done
        Reading extended state information
        Initializing package states... Done
        Building tag database... Done
        The following packages are BROKEN:
          libapache2-mod-php5 php5-cli php5-curl php5-mysql php5-xsl
        The following packages have been automatically kept back:
          libdns35 libisc35 mysql-common
        The following packages have been kept back:
          bind9-host dnsutils libbind9-30 libisccfg30 liblwres30 mysql-server
          php-pear php5 php5-dev php5-imagick php5-imap php5-mcrypt
        The following NEW packages will be installed:
          php5-gd
        The following packages will be upgraded:
          php5-common
        1 packages upgraded, 1 newly installed, 0 to remove and 20 not upgraded.
        Need to get 475kB of archives. After unpacking 275kB will be used.
        The following packages have unmet dependencies:
          php5-xsl: Depends: php5-common (= 5.2.4-2ubuntu5.10) but 5.2.14-0.dotdeb.0 is to be installed.
          php5-curl: Depends: php5-common (= 5.2.4-2ubuntu5.10) but 5.2.14-0.dotdeb.0 is to be installed.
          php5-mysql: Depends: php5-common (= 5.2.4-2ubuntu5.10) but 5.2.14-0.dotdeb.0 is to be installed.
          php5-cli: Depends: php5-common (= 5.2.4-2ubuntu5.10) but 5.2.14-0.dotdeb.0 is to be installed.
          libapache2-mod-php5: Depends: php5-common (= 5.2.4-2ubuntu5.10) but 5.2.14-0.dotdeb.0 is to be installed.
        Resolving dependencies...
        The following actions will resolve these dependencies:
        
        Upgrade the following packages:
        libapache2-mod-php5 [5.2.4-2ubuntu5.10 (hardy-updates, hardy-security, now) ->
        5.2.14-0.dotdeb.0 (<NULL>)]
        php5-cli [5.2.4-2ubuntu5.10 (hardy-updates, hardy-security, now) -> 5.2.14-0.dotdeb.0 (<NULL>)]
        php5-curl [5.2.4-2ubuntu5.10 (hardy-updates, hardy-security, now) -> 5.2.14-0.dotdeb.0 (<NULL>)]
        php5-mysql [5.2.4-2ubuntu5.10 (hardy-updates, hardy-security, now) -> 5.2.14-0.dotdeb.0 (<NULL>)]
        php5-xsl [5.2.4-2ubuntu5.10 (hardy-updates, hardy-security, now) -> 5.2.14-0.dotdeb.0 (<NULL>)]
        
        Score is 340
        
        Accept this solution? [Y/n/q/?] y
        The following packages have been automatically kept back:
          libdns35 libisc35 mysql-common
        The following packages have been kept back:
          bind9-host dnsutils libbind9-30 libisccfg30 liblwres30 mysql-server
          php-pear php5 php5-dev php5-imagick php5-imap php5-mcrypt
        The following NEW packages will be installed:
          php5-gd
        The following packages will be upgraded:
          libapache2-mod-php5 php5-cli php5-common php5-curl php5-mysql php5-xsl
        6 packages upgraded, 1 newly installed, 0 to remove and 15 not upgraded.
        Need to get 5893kB of archives. After unpacking 1078kB will be used.
        Do you want to continue? [Y/n/?] y

  - Обновить все, что осталось:

        sudo aptitude safe-upgrade

  - Перезапустить на всякий случай `apache`:

        sudo /etc/init.d/apache2 restart

**Ссылки:**

  * [PHP GD library on Ubuntu Server 8.04.x LTS](http://drupal.org/node/540838)
  * [Dotdeb packages are now signed!](http://www.dotdeb.org/2010/07/11/dotdeb-packages-are-now-signed/)
