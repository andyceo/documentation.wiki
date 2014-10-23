Устанавливаем и настраиваем систему мониторинга cacti.

  - Устанавливаем необходимые компоненты для работы cacti:<code bash>
sudo aptitude update
sudo aptitude install mysql-server apache2 php5 php5-cli php5-mysql php5-mysql libapache2-mod-php5
sudo aptitude install snmp php5-snmp rrdtool libart-2.0-2 libperl5.8 libphp-adodb librrd2 libsensors3 libsnmp-base libsnmp15 dbconfig-common
sudo aptitude update
sudo aptitude upgrade
</code>
  - извлечь свежий релиз cacti из svn в папку (в моем случае папка называется ''cacti.ruware.com''), которая будет видна из интернета и которую будет обрабатывать ''apache2'' (в моем случае это ''~/hosts/''):<code bash>
cd ~/hosts
svn co svn://svn.cacti.net/cacti/cacti/branches/0.8.7 cacti.ruware.com
</code>
  - Установить корректные права на папки ''rra/'' и ''log/'': <code bash>
cd ~/hosts/cacti.ruware.com
sudo chown -R user:www-data rra/ log/
sudo chmod 
</code>Здесь ''user'' - пользователь, который будет выполнять ''cron'', ''www-data'' - группа веб-сервера.
  - Создать и настроить базу данных для cacti. Импортировать содержимое базы данных cacti. Создать пользователя этой базы данных:<code bash>
mysqladmin -u root create cacti -p
cd ~/hosts/cacti.ruware.com
mysql cacti < cacti.sql -u root -p 

Logon to mysql
mysql -u root -p

Setup cacti database permissions:
GRANT ALL ON cacti.* TO cacti@localhost IDENTIFIED BY 'somepassword';
flush privileges;
exit
</code>Можно использовать для этого командную строку, как показано выше, а можно использовать phpMyAdmin. Внимание: после данных манипуляций, мы полагаем, что была создана база данных с именем ''cacti'', пользователь с именем ''cacti'', с паролем ''somepassword''.
  - Отредактировать файл конфигурации с параметрами MySQL: ''/usr/share/cacti/include/config.php'':<code php>
$database_type = "mysql";
$database_default = "cacti";
$database_hostname = "localhost";
$database_username = "cacti";
$database_password = "somepassword";
$database_port = "3306";
</code>
  - Если у вашего php лимит памяти на скрипт меньше чем 128Мб, тогда изменить настройки php в файле ''/etc/php5/apache2/php.ini'', установив ''memory_limit'':<code ini>memory_limit=128m</code>, или создайте файл ''.htaccess'' в папке ''cacti'' с содержанием:<code apache>php_value memory_limit 128M</code>
  -   - Вставить в cron своего пользователя (команда ''crontab -e'', в данном примере это пользователь ''user'') такую строку:<code bash>*/5 * * * * php /home/user/hosts/cacti.ruware.com/poller.php > /dev/null 2>&1</code>
  - Создать виртульный хост для apache2 в директории ''/etc/apache2/sites-available'':<file apache2 cacti.ruware.com>
#cacti.ruware.com

<VirtualHost *:80>
  ServerName  cacti.ruware.com
  #ServerAlias www.cacti.ruware.com
  DocumentRoot /home/user/hosts/cacti.ruware.com

  ErrorLog /home/user/logs/cacti.ruware.com-error.log
  LogLevel warn
  CustomLog /home/user/logs/cacti.ruware.com-access.log combined
  ServerSignature Off
</VirtualHost>
</file>
  - Подключить этот хост: <code bash>sudo a2ensite cacti.ruware.com</code>
  - Перезапустить Apache: <code bash>sudo /etc/init.d/apache2 restart</code>


Проблема с файлом ''/etc/cacti/debian.php'' для поллера ''php /usr/share/cacti/site/poller.php''. Решение:

<code bash>
sudo chown www-data:www-data /etc/cacti/debian.php
sudo chmod 755 /etc/cacti/debian.php
</code>



**Источники:**
  * [[http://www.cacti.net/]]
  * [[http://ubuntuforums.org/showthread.php?p=4446832|Installing Cacti Version 0.8.7 on Ubuntu 7.10 Server]]
  * [[http://code.google.com/p/mysql-cacti-templates/|mysql-cacti-templates]]