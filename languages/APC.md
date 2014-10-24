## Установка APC ##

    sudo aptitude install php-apc

Настройки (содержимое файла `/etc/php5/conf.d/apc.ini`) см. здесь: [apc.ini](languages/config/apc.ini)

Тест: `ab -n 50 -c 1 -d http://mystats.com/hlstats.php`

Источник: [Ускорение Apache/PHP с помощью APC](http://hlmod.ru/forum/veb-tehnologii/338-uskorenie-apache-php-s-pomoshu-apc.html)