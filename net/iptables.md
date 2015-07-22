Посмотреть, а потом удалить все правила:

    iptables -vnL
    iptables -F
    iptables -X

В Ubuntu 14.04 iptables можно настроить так: https://major.io/2009/11/16/automatically-loading-iptables-on-debianubuntu/

Отличная документация на русском языке: [Iptables](http://help.ubuntu.ru/wiki/iptables)