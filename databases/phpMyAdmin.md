## Установка ##

    git clone git://phpmyadmin.git.sourceforge.net/gitroot/phpmyadmin/phpmyadmin pma.ruware.com
    cd pma.ruware.com
    git pull
    git checkout RELEASE_3_3_8

или вместо последней строчки `git checkout RELEASE_3_3_8`:

`git checkout origin/MAINT_3_3_8`

или:  

    git branch --track MAINT_3_3_8 origin/MAINT_3_3_8
    git checkout MAINT_3_3_8


## Как установить phpMyAdmin со всеми возможностями ##

  - Создать файл .htaccess (прописать там запрещения для файлов .svn и т.п.)
  - Создать конфиг из примера
  - Задать Blowfish в конфиге
  - Создать пользователя базы данных pma
  - Выполнить скрипт создания таблиц в ./scripts/create_tables.sql
  - Задать необходимые переменные в config.inc.php для работы с доп. возможностями

## Самая быстрая установка: через пакеты ##

Ставим phpmyadmin через пакеты: https://launchpad.net/~nijel/+archive/phpmyadmin

    sudo apt-add-repository ppa:nijel/phpmyadmin
    sudo aptitude install phpmyadmin

Если у нас стоит nginx перед apache, то нужно добавить в основной сервер nginx (тот, который отвечает за localhost) информацию о директории phpmyadmin:

    # этот сервер - внутри сервера с localhost
    server {
            location /phpmyadmin {
                   root /usr/share/;
                   index index.php index.html index.htm;
                   location ~ ^/phpmyadmin/(.+\.php)$ {
                           try_files $uri =404;
                           root /usr/share/;
                           proxy_pass http://backend;
                           include /etc/nginx/proxy.conf;
                   }
            }
    }

Источник: http://itbuben.org/blog/Unix-way/1740.html

Вот настройка через отдельный хост (например, `pma.lc`):

Если вы выбрали при установке конфигурировать Apache, то у вас будет симлинк `/etc/apache2/conf.d/phpmyadmin.conf`, который ссылается на `/etc/phpmyadmin/apache.conf`. Если он есть, то можете нижеследующий конфиг прописать в конце этого файлика, если же его нет, то создайте конфиг в отдельном файле, например, `pma.lc`, в папке `/etc/apache2/sites-available`.

**Apache:**

    # phpmyadmin separate virtual host configuration
    <VirtualHost 127.0.0.1:8080>
        ServerName pma.lc

        DocumentRoot /usr/share/phpmyadmin

        ErrorLog /var/log/apache2/phpmyadmin.error.log
        # Possible values include: debug, info, notice, warn, error, crit, alert, emerg.
        LogLevel warn
        
        CustomLog /var/log/apache2/phpmyadmin.access.log combined
    </VirtualHost>

**Nginx:**

    # phpmyadmin virtual host config

    server {
    listen   80;
    server_name pma.lc;

    root /usr/share/phpmyadmin;

    location ~ \.php$ {
        proxy_pass  http://backend;
        include     /etc/nginx/proxy.conf;
    }

    #location @apache {
    #    proxy_pass  http://backend;
    #    include     /etc/nginx/proxy.conf;
    #}

    #log_not_found off;
    #error_page 404 403 = @apache;

    location ~ /\.ht {
        deny  all;
    }

    }

====== Обновление ======

В папке проекта сделать:
<code bash>
git pull
git checkout RELEASE_3_3_8
</code>


====== Пример конфигурационного файла (Версия 3.3.4) ======

<file php config.inc.php>
<?php
/* vim: set expandtab sw=4 ts=4 sts=4: */
/**
 * phpMyAdmin sample configuration, you can use it as base for
 * manual configuration. For easier setup you can use setup/
 *
 * All directives are explained in Documentation.html and on phpMyAdmin
 * wiki <http://wiki.phpmyadmin.net>.
 *
 * @version $Id: config.sample.inc.php 12304 2009-03-24 12:56:58Z nijel $
 * @package phpMyAdmin
 */

/*
 * This is needed for cookie based authentication to encrypt password in
 * cookie
 */
$cfg['blowfish_secret'] = 'blowfish_secret'; /* YOU MUST FILL IN THIS FOR COOKIE AUTH! */

/*
 * Servers configuration
 */
$i = 0;

/*
 * First server
 */
$i++;
/* Authentication type */
$cfg['Servers'][$i]['auth_type'] = 'cookie';
/* Server parameters */
$cfg['Servers'][$i]['host'] = 'localhost';
$cfg['Servers'][$i]['connect_type'] = 'tcp';
$cfg['Servers'][$i]['compress'] = false;
/* Select mysqli if your server has it */
$cfg['Servers'][$i]['extension'] = 'mysqli';
$cfg['Servers'][$i]['AllowNoPassword'] = false;

/* rajk - for blobstreaming */
$cfg['Servers'][$i]['bs_garbage_threshold'] = 50;
$cfg['Servers'][$i]['bs_repository_threshold'] = '32M';
$cfg['Servers'][$i]['bs_temp_blob_timeout'] = 600;
$cfg['Servers'][$i]['bs_temp_log_threshold'] = '32M';

/* User for advanced features */
$cfg['Servers'][$i]['controluser'] = 'phpmyadmin';
$cfg['Servers'][$i]['controlpass'] = 'secret';
/* Advanced phpMyAdmin features */
$cfg['Servers'][$i]['pmadb'] = 'phpmyadmin';
$cfg['Servers'][$i]['bookmarktable'] = 'pma_bookmark';
$cfg['Servers'][$i]['relation'] = 'pma_relation';
$cfg['Servers'][$i]['table_info'] = 'pma_table_info';
$cfg['Servers'][$i]['table_coords'] = 'pma_table_coords';
$cfg['Servers'][$i]['pdf_pages'] = 'pma_pdf_pages';
$cfg['Servers'][$i]['column_info'] = 'pma_column_info';
$cfg['Servers'][$i]['history'] = 'pma_history';
$cfg['Servers'][$i]['tracking'] = 'pma_tracking';
$cfg['Servers'][$i]['designer_coords'] = 'pma_designer_coords';
/* Contrib / Swekey authentication */
// $cfg['Servers'][$i]['auth_swekey_config'] = '/etc/swekey-pma.conf';

/*
 * End of servers configuration
 */

/*
 * Directories for saving/loading files from server
 */
$cfg['UploadDir'] = '';
$cfg['SaveDir'] = '';

//added by andyceo
//$cfg['LoginCookieValidity'] = 3600;
?>
</file>

**Ссылки:**
  * [[http://www.phpmyadmin.net/home_page/index.php|Официальный сайт]]
  * [[http://phpmyadmin.git.sourceforge.net/git/gitweb.cgi?p=phpmyadmin/phpmyadmin;a=summary|Репозиторий GIT]]



Со страницы о веб-серверах:

===== Установка и настройка из пакетов phpmyadmin и прочего подобного софта =====

==== Apache ====

Если вы выбрали при установке конфигурировать Apache, то у вас будет симлинк ''/etc/apache2/conf.d/phpmyadmin.conf'', который ссылается на ''/etc/phpmyadmin/apache.conf''. Если он есть, то можете нижеследующий конфиг прописать в конце этого файлика, если же его нет, то создайте конфиг в отдельном файле, например, ''pma'', папке ''/etc/apache2/sites-available''.

<code apache>
# phpmyadmin separate virtual host configuration
<VirtualHost 127.0.0.1:8080>
    ServerName pma.lc
    DocumentRoot /usr/share/phpmyadmin
    ErrorLog /var/log/apache2/phpmyadmin.error.log
    LogLevel warn
    CustomLog /var/log/apache2/phpmyadmin.access.log combined
</VirtualHost>
</code>

==== Nginx ====

Конфигурация для доступности phpmyadmin через ''localhost/phpmyadmin''. Прописать этот ''location'' в файле ''/etc/nginx/sites-available/default'':
<code nginx>
        # andyceo added for phpmyadmin
        location /phpmyadmin {
               root /usr/share/;
               index index.php index.html index.htm;
               location ~ ^/phpmyadmin/(.+\.php)$ {
                 try_files $uri =404;
                 root /usr/share/;
                 proxy_pass  http://backend;
                 include     /etc/nginx/proxy.conf;
               }
               # unnessary options
               #location ~* ^/phpmyadmin/(.+\.(jpg|jpeg|gif|css|png|js|ico|html|xml|txt))$ {
                 #root /usr/share/;
               #}
        }
</code>


Конфигурация для доступности phpmyadmin через домен ''pma.lc''. Файл создать в ''/etc/nginx/sites-available'', назвать ''phpmydmin'':

<code nginx>
server {
listen  443;       # https
listen  80;        # http

server_name pma.lc;

root /usr/share/phpmyadmin/;

include /etc/nginx/ssl/ruware.conf; # подключение сертификатов ssl от компании ruware

if ( $scheme = "http" ) {
    rewrite ^/(.*)$  https://$host/$1  permanent;
}

location ~ \.php$ {
    proxy_pass      http://backend;
    include         /etc/nginx/proxy.conf;
}

location ~ /\.ht {
    deny  all;
}
</code>