**Инструкция действительна для Ubuntu 13.10, Ubuntu 14.04 и Apache 2.4.**

Данная страница описывает оптимальную конфигурацию веб-сервера Apache2 в Ubuntu, когда он используется в качестве единственного, основного веб-сервера.

## Инструкция ##

1. Установить веб-сервер Apache:

        sudo aptitude install apache2

2. Создать файл `standalone.conf` в папке `/etc/apache2/conf_available/`:

        sudo touch /etc/apache2/conf_available/standalone.conf

3. Содержимое файла [standalone.conf](webservers/config/apache/standalone.conf) Скопируйте его в ваш файл `/etc/apache2/conf_available/standalone.conf`.

4. Подключить его командой

        sudo a2enconf standalone

5. Поправить остальную конфигурацию Апача так, как вам необходимо

6. Перезапустить Apache

        sudo service apache2 restart

## Статус сервера Apache

- http://petrenco.com/php.php?txt=106
- http://www.simplecoding.org/opredelyaem-nagruzku-na-server-apache.html
