====== Remote Desktop, или удаленный рабочий стол ======

Здесь собраны советы, настройки, мануалы по использованию удаленного рабочего стола в Ubuntu.

===== VNC (Virtual Network Computing) =====

Устанавливаем сервер на удаленную машину:

<code bash>sudo aptitude install vnc4server</code>

Далее запускаем его:

<code bash>vncserver -geometry 1280x800 -depth 24 :1</code>

После этого можно подключаться к нашему серверу извне, через Remmina.

Посмотреть в процессах, висит ли сервер vnc:
<code bash>ps aux | grep vnc</code>

Убить сервер на дисплее ":1"
<code bash>vncserver -kill :1</code>
Запускать эту команду надо из-под того же пользователя, который стартовал сервер.

Просмотреть текущее разрешение экрана:
<code bash>xwininfo -root</code>