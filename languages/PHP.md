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
