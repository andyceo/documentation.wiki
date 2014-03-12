**Протестировано под Ubuntu 8.04 и Ubuntu 10.04.**


## Установка mysql ##

    sudo aptitude install mysql-server mysql-client


## Настройка mysql ##

Ограничение на количество открываемых файлов накладывает операционная система. http://dev.mysql.com/doc/refman/5.1/en/table-cache.html

Системные переменные `table_open_cache`, `max_connections`, и `max_tmp_tables` определяют максимальное количество файлов, которые сервер может держать открытыми. При увеличении одного или нескольких этих значений, можно столкнуться с лимитом накладываемым операционной системой по количеству открытых файловых дескрипторов на один процесс. Большинство операционных систем позволяют увеличить лимит открытых файлов (`open-files limit`), однако способ существенно различается от системы к системе. Сверьтесь с документацией вашей операционной системы на предмет возможности увеличения лимита и способа это сделать.

Переменная `table_open_cache` соотносится с `max_connections`. К примеру, для 200 одновременных соединений вы должны установить размер кеша таблицы (`table cache size`), по меньшей мере, 200 × N, где N - максимальное количество таблиц к объединению (`JOIN`) в любом из исполняемых запросов. Также необходимо зарезервировать еще немного для дескрипторов временных таблиц и файлов.

А также http://www.hostcms.ru/documentation/server/mysql/

Файл настроек на конфигурацию с 2-мя Гб памяти. Помимо БД на сервере будут еще веб-сервер, фтп-сервер.

    # @see http://dev.mysql.com/doc/mysql/en/server-system-variables.html
    # Remember to edit /etc/mysql/debian.cnf when changing the socket location.
    [client]
    port            = 3306
    socket          = /var/run/mysqld/mysqld.sock

    # This was formally known as [safe_mysqld]. Both versions are currently parsed.
    [mysqld_safe]
    socket          = /var/run/mysqld/mysqld.sock
    nice            = 0

    [mysqld]
    user            = mysql
    pid-file        = /var/run/mysqld/mysqld.pid
    socket          = /var/run/mysqld/mysqld.sock
    port            = 3306
    basedir         = /usr
    datadir         = /var/lib/mysql
    tmpdir          = /tmp
    lc-messages-dir = /usr/share/mysql
    skip-external-locking

    bind-address            = 127.0.0.1

    max_allowed_packet      = 16M
    thread_stack            = 128K
    thread_cache_size       = 8
    max_connections         = 20

    myisam-recover          = DEFAULT

    # table_open_cache was previously known as table_cache in MySQL 5.1.2 and earlier.
    table_open_cache        = 1024
    thread_concurrency      = 8

    max_heap_table_size     = 32M
    tmp_table_size          = 32M

    # key_buffer_size was previously known as key_buffer
    key_buffer_size         = 64M
    key_cache_division_limit= 70

    sort_buffer_size        = 16M
    read_buffer_size        = 4M
    read_rnd_buffer_size    = 4M
    myisam_sort_buffer_size = 4M

    # Query Cache Configuration
    query_cache_limit       = 1M
    query_cache_size        = 32M
    query_cache_type        = 1


    # Error logging goes to syslog. This is a Debian improvement :)
    # Error logging goes to syslog due to /etc/mysql/conf.d/mysqld_safe_syslog.cnf.
    #
    # Here you can see queries with especially long duration
    log_slow_queries        = /var/log/mysql/mysql-slow.log
    long_query_time         = 3
    #log-queries-not-using-indexes #it save MANY simple queries, so commented


    #
    # The following can be used as easy to replay backup logs or for replication.
    # note: if you are setting up a replication slave, see README.Debian about
    #       other settings you may need to change.
    #server-id              = 1
    #log_bin                = /var/log/mysql/mysql-bin.log
    expire_logs_days        = 10
    max_binlog_size         = 100M
    #binlog_do_db           = include_database_name
    #binlog_ignore_db       = include_database_name
    #
    # * InnoDB
    #
    # InnoDB is enabled by default with a 10MB datafile in /var/lib/mysql/.
    # Read the manual for more InnoDB related options. There are many!
    #
    # * Security Features
    #
    # Read the manual, too, if you want chroot!
    # chroot = /var/lib/mysql/
    #
    # For generating SSL certificates I recommend the OpenSSL GUI "tinyca".
    #
    # ssl-ca=/etc/mysql/cacert.pem
    # ssl-cert=/etc/mysql/server-cert.pem
    # ssl-key=/etc/mysql/server-key.pem
    innodb_buffer_pool_size = 1024M

    [mysqldump]
    quick
    quote-names
    max_allowed_packet      = 16M

    [mysql]
    #no-auto-rehash # faster start of mysql but no tab completition

    [isamchk]
    key_buffer             = 16M


    #
    # * IMPORTANT: Additional settings that can override those from this file!
    #   The files must end with '.cnf', otherwise they'll be ignored.
    #
    !includedir /etc/mysql/conf.d/

### MyISAM ###

Раздел в разработке.

### InnoDB ###

  * **innodb_buffer_pool_size** - это очень важный параметр для настройки InnoDB. Таблицы этого типа гораздо более чувствительны к размеру буфера, нежели MyISAM. MyISAM может нормально работать даже при дефолтном значении `buffer_size`, в отличии от InnoDB, производительность которых будет заметно ниже при значении `innodb_buffer_pool_size` по умолчанию и больших объемах данных. Также пул буферов InnoDB самостоятельно кэширует индексы и данные, так что не нужно оставлять место для кэша ОС. Обычно предполагается выделение 70 - 80% памяти для серверов, на которых ничего не запущено, кроме InnoDB. Некоторые правила key_buffer применимы и в этом параметре: если у вас небольшие объемы данных и они не собираются стремительно увеличиваться, не завышайте значение innodb_buffer_pool_size, вы сможете найти свободной оперативной памяти лучшее применение. Вот формула в виде запроса, предложенная [здесь](http://dba.stackexchange.com/questions/4303/optimizing-innodb-default-settings), вычисляющая рекомендованное значение этого буфера:

        SELECT CONCAT(ROUND(KBS/POWER(1024,IF(Power1024<0,0,
        IF(Power1024>3,0,Power1024)))+0.49999),SUBSTR(' KMG',IF(Power1024<0,0,
        IF(Power1024>3,0,Power1024))+1,1)) recommended_innodb_buffer_pool_size
        FROM (SELECT SUM(data_length+index_length) KBS FROM information_schema.tables
        WHERE engine='InnoDB') A,(SELECT 2 Power1024) B;

  * **innodb_additional_mem_pool_size** - этот параметр не имеет сильного влияния на производительность. По крайней мере в операционных системах с грамотным распределением памяти. Но вы можете установить значение этого параметра раным 20MB (иногда больше) и вы можете видеть сколько памяти выделяет InnoDB для различных нужд.
  * **innodb_flush_log_at_trx_commit** - Вам кажется, что InnoDB в сто раз медленнее MyISAM? Вероятно, вы забыли изменить значение этого параметра. Значение по умолчанию 1 означает, что после каждой завершенной транзакции (или после изменения состояния транзакции) лог должен быть сброшен на диск. Это достаточно дорогая операция, особенно если у вас нет Battery backed up cache. Многие приложения, особенно те, в которых раньше использовался MyISAM будут хорошо работать при значении 2, который означает, что не надо сбрасывать буфер на диск, а следует отправить его в кэш операционной системы. Лог по-прежнему будет сбрасываться на диск каждую секунду и максимум, что вы можете потерять - это 1-2 секунды записей. Значение 0 обеспечивает более высокую скорость, но и более низкую надежность. Есть вероятность потерять транзакции даже при падении mysql-сервера. При значении равном 2 единственная возможность потерять данные - это фатальный сбой операционной системы.
  * **innodb_flush_method** = O_DSYNC (обычно - другой параметр. посоветовал Панов)

Ссылки: http://maxq.ru/lib/53/

## Дампы ##

Сделать дамп:

    mysqldump -u root -p mydatabase > mydatabase.sql

Залить дамп:

    mysql -u root -p mydatabase  < dump.sql

Ссылки:

  http://dhampik.ru/blog/import-mysql-dump

## Работа с большими дампами ##

Чтобы разделить большой дамп по кускам на каждую таблицу при встрече `CREATE TABLE`, можно использовать такой скрипт:

    cat dumpfile.sql | awk 'BEGIN {
    output = "comments"; } $data ~ /^CREATE TABLE/ {
     close(output);
     output = substr($3,2,length($3)-2); }
    { print $data >> output }'

Если возникает ошибка вроде

    awk: program limit exceeded: maximum number of fields size=32767
      FILENAME="-" FNR=620 NR=620

то надо заменить `awk` на `gawk`.

Чтобы разделить большой дамп по кускам на каждую таблицу при встрече `DROP TABLE IF EXISTS`, можно использовать такой скрипт:

    cat dumpfile.sql | gawk 'BEGIN {
    output = "comments"; } $data ~ /^DROP TABLE IF EXISTS/ {
    close(output);
    output = substr($5,2,length($5)-3) ".sql"; }
    { print $data >> output }'

Источник: http://www.mindraven.com/blog/mysql/splitting-a-very-large-mysql-dump-file/

Есть еще несколько способов для разбиения файла на несколько. Допустим, что надо разделить огромный дамп на два. Первый кусок - от начала и до строки, где встречается `DROP TABLE IF EXISTS trololo;`, а другой кусок - от строки `DROP TABLE IF EXISTS trololo;` до конца файла. Номер строки `DROP TABLE IF EXISTS trololo`;` можно узнать так:

    grep -n 'DROP TABLE IF EXISTS `trololo`;' dump.sql

где `dump.sql` - имя файла вашего большого дампа. Допустим, эта команда выдала что-то вроде:

    17819:DROP TABLE IF EXISTS `trololo`;

Теперь используем команду `split`:

    split -l 17818 dump.sql

Дамп `dump.sql` разделится на несколько файлов (не обязательно 2), в которые будут записаны ровно 17818 строк. Этот способ удобен, если искомая строка, на которой надо разбить файл, находится ближе к концу файла (номер строки больше половины количества строк), тогда он гарантированно разобьется на 2 файла и не побьет, например, транзакции в дампе.

Еще один способ, это доработать следующий скрипт:

    #!/usr/bin/env python3

    f = 'forum.2011_10_20.sql'
    of = open('dump.sql', 'w')
    flag = False

    for ln, l in enumerate(open(f, 'rt')):
        if flag or (l and l[:38] == 'DROP TABLE IF EXISTS `trololo`;'):
            flag = True
            of.write(l)

    print('All done!')
    of.close()

Однако, лично у меня этот скрипт вызвал ошибку:

    andyceo@mycomp:~$ ./split.py
    Traceback (most recent call last):
      File "./split.py", line 9, in <module>
        for ln, l in enumerate(open(f, 'rt')):
      File "/usr/lib/python3.2/codecs.py", line 300, in decode
        (result, consumed) = self._buffer_decode(data, self.errors, final)
    UnicodeDecodeError: 'utf8' codec can't decode byte 0x86 in position 1329: invalid start byte

В чем ее причина, я не знаю. Мой дамп был на 15 Гб.

PS: Также можно использовать `split` (http://philipp.cuntz.org/2011/01/linux-split-large-text-files.html, http://ru.wikipedia.org/wiki/Split)

## Создать нового MySQL-пользователя ##

Создать нового MySQL пользователя и предоставить ему все права на некую базу данных очень просто:

    GRANT ALL PRIVILEGES ON database.* TO 'user'@'localhost' IDENTIFIED BY 'password';

Если вы хотите предоставить пользователю возможность соединения не только с локального хоста, а вообще без всяких ограничений с любого IP-адреса, не забудьте в файле `/etc/my.cnf` закомментировать команду `bind-address`:

    #bind-address = 127.0.0.1

и заменить в предыдущей команде 'localhost' на '%':

    GRANT ALL PRIVILEGES ON database.* TO 'user'@'%' IDENTIFIED BY 'password';

## Смена пароля для root (и других пользователей) ##

Свой пароль можно поменять через:

    SET PASSWORD = PASSWORD('пароль')

Пароль определенного пользователя можно поменять через:

    SET PASSWORD FOR логин@localhost = PASSWORD('пароль');
    SET PASSWORD FOR логин@"%" = PASSWORD('пароль');

тоже самое делают:

    UPDATE mysql.user SET Password=PASSWORD('пароль') WHERE User='логин' AND Host='localhost';
    FLUSH PRIVILEGES;

или

    GRANT USAGE ON БД.* TO логин@localhost IDENTIFIED BY 'пароль';

или

    mysqladmin -u логин password пароль

* http://ubuntu.flowconsult.at/en/mysql-set-change-reset-root-password/
* http://www.thegeekstuff.com/2009/07/change-reset-mysql-root-password-on-unix-linux/
* http://www.opennet.ru/tips/info/606.shtml


## Перенос MySQL с одного сервера на другой ##

- Сначала надо выключить mysql на старом сервере:

        sudo /etc/init.d/mysql stop

- Затем всю папку `/var/lib/mysql` положить в один ахив tar:

        cd /var/lib
        sudo tar -cf mysql.tar mysql

- Залить на новый сервер этот архив

- Распаковать:

        sudo tar -xf mysql.tar

- Переместить получившуюся директорию `mysql` в `/var/lib`

- Поставить на нее следующие права и владельца:

- TODO:Поправить права и владельцев директорий и папок:

        sudo find /var/www/ -type f -exec chmod 644 {} \;
        sudo find /var/www/ -type d -exec chmod 755 {} \;
        sudo chown  www-data:www-data -R /var/www/

- поправить пароль для пользователя `debian-sys` в файле `/etc/mysql/debian.cnf` на тот, что был на старом сервере. Или использовать такой метод:

        # killall mysqld
        # mysqld_safe --skip-grant-table
        ^Z
        # bg
        # mysql -u root
        > UPDATE mysql.user SET Password = PASSWORD( 'новый пароль' )
        WHERE user.Host = 'localhost'
        AND user.User = 'debian-sys-maint';
        > exit
        # fg
        ^C
        # /etc/init.d/mysql start

    Источник: http://www.opennet.ru/tips/info/1549.shtml


## Обновление с помошью dotdeb.org ##

Что получилось?
Запуск

    sudo aptitude dist-upgrade

попытался обновить мне `mysql-server`, но:

    invoke-rc.d: initscript mysql, action "start" failed.
    dpkg: error processing mysql-server-5.1 (--configure):
     subprocess post-installation script returned error exit status 1
    dpkg: dependency problems prevent configuration of mysql-server:
     mysql-server depends on mysql-server-5.1; however:
      Package mysql-server-5.1 is not configured yet.
    dpkg: error processing mysql-server (--configure):
     dependency problems - leaving unconfigured
    Errors were encountered while processing:
     mysql-server-5.1
     mysql-server

Это произошло потому, что нужно было избавиться от пакета `mysql-common` через `purge` (и все зависимые от него пакеты), а затем с чистого листа установить `mysql-server`:

    sudo aptitude purge mysql-common

Если спросит про другие пакеты, которые тоже надо удалить, соглашайтесь!!!

ВНИМАНИЕ! Это все мне также удалило `proftpd`, и `proftpd-mysql` (надо ставить заново).

Также перестал работать `cacti` и версия `mysql-server` отличается от версии `mysql-client`.

ВНИМАНИЕ! Файл настроек `/etc/my.cnf` обнулился (ведь мы сделали `purge`, поэтому нужен бэкап настроек). Однако не забыть убрать упоминание о BerkeleyDB!! а то будет ошибка.

**Источники:**
* [dpkg: error processing mysql-server (--configure)](http://ubuntuforums.org/showthread.php?t=873171)
* [Mysql fails to install after "aptitude purge mysql-server --purge-unused"](http://www.linux-archive.org/debian-user/108744-mysql-fails-install-after-aptitude-purge-mysql-server-purge-unused.html)
