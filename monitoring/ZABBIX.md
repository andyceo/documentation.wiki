http://www.zabbix.com/

Для заббикса можно создать следующий .htaccess-файл, чтобы не править php.ini:

<file apache2 .htaccess>
php_value max_execution_time 600
php_value date.timezone Europe/Moscow
</file>
