====== Сеть ======

**Команды, утилиты и программы для работы с сетью в Ubuntu Linux.**

===== Как постучать на определенный порт на удаленном сервере? =====

Пинг (ping) утилита не позволит вам постучать на определенный порт удаленного сервера. Чтобы увидеть, является ли конкретный порт открыт на удаленном сервере можно использовать порт-сканера, таких как Nmap или просто попробовать подключиться (IP-адрес:порт) с использованием Telnet. В приведенном ниже примере мы проверяем TCP порт 80 открыт принимающей google.com:
<code bash>nmap -p 80 -sT google.com</code>
или
<code bash>nmap -p 80 google.com</code>
Чтобы проверить порт UDP 80 использования:
<code bash>nmap -p 80 -sU google.com</code>
Другой способ проверить, является ли определенный порт открыт на удаленный сервер с использованием Telnet команды. Ниже мы проверить, является ли порт 443 для принимающих google.com открыта:
<code bash>
telnet google.com 443
Trying 74.125.237.19...
Connected to google.com.
Escape character is '^]'.
</code>
Вывод выше показывает, что порт 433 открыт на принимающей стороне google.com.

**Источник совета:** http://metalcandy.ru/faq/linux-faq/523-how-do-i-ping-a-specific-port-of-a-remote-server


===== Как примонтировать удаленную samba-папку =====

Этот вопрос обуял меня, когда я замучался открывать в VLC файлы, находящиеся в открытых Samba-папках на других компьютерах сети. VLC не работает по протоколу smb, а открытие файлов через .gvfs не работало. Итак, простой рецепт:

  - поставить пакет cifs-utils: <code bash>sudo aptitude install cifs-utils</code>
  - создать папку, куда будет монтироваться удаленная samba-папка: <code bash>sudo mkdir /mnt/torrents</code>
  - <code bash>sudo mount -t cifs //192.168.1.100/torrents/ /mnt/torrents -o username=<USERNAME_ON_REMOTE_COMPUTER>,password=<PASSWORD_ON_REMOTE_COMPUTER>,iocharset=utf8</code>

**Источник:** http://the-bosha.ru/2010/07/26/montirovanie-udalyonnyih-ftp-i-samba-direktoriy-v-lokalnuyu/