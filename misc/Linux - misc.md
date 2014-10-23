  - Подключить к Интернету, через кабель.
  - Обновить сведения о пакетах: System/Administration/Update Manager
  - Установить aptitude, т.к. его нет в Ubuntu 10.10 по умолчанию: <code bash>sudo apt-get install aptitude</code>
  - Обновить ядро на серверное, чтобы поддерживал PAE - память больше 4Gb: <code bash>sudo aptitude install linux-generic-pae</code> и согласиться притянуть то, что этот пакет потащит. Подробности: https://help.ubuntu.com/community/EnablingPAE
  - Удалить старые не-PAE пакеты: <code bash>sudo aptitude remove linux-generic linux-image-generic linux-headers-generic</code>
  - И если нужно, вручную удалить их из GRUB: <code bash>sudo aptitude remove linux-image-<version number>-generic linux-headers-<version number>-generic</code>
  - Установить проприетарные драйверы для беспроводного адаптера: System/Administration/Additional Drivers
  - Почистить систему от старых пакетов: <code bash>sudo aptitude clean</code>
  - Обновить язык системы: System/Administration/Язык системы
  - Улучшим работу swap: https://help.ubuntu.com/community/SwapFaq#What%20is%20swappiness%20and%20how%20do%20I%20change%20it?
  - Если при установке системы для windows-диска мы забыли проставить точку монтирования, то потом это нужно будет сделать вручную, отредактировав файл /etc/fstab. Чтобы не делать этого вручную, можно поставить GUI-оболочку - pysdm:<code bash>
sudo aptitude install pysdm
sudo pysdm
</code>
  - Можно запустить Keepass 2.x, установив Mono:<code bash>
sudo apt-get install mono-devel libmono-winforms2.0-cil
mono KeePass.exe
</code>
    см. http://www.webupd8.org/2010/09/how-to-run-keepass-password-safe-in.html
  - Управление обоями:
    - Wally: [[http://itshaman.ru/it-programmy-dlya-linux/260/wally-avtomaticheskaya-smena-fona-rabochego-stola-dlya-vsekh-os|Wally - автоматическая смена фона рабочего стола для всех ОС]], а также на английском полезно взглянуть: [[http://www.liberiangeek.net/2010/09/automatically-change-desktop-background-ubuntu-10-10-maverick-meerkat-wally/|Automatically Change Desktop Background in Ubuntu 10.10 Maverick Meerkat with Wally]] 
      После установки необходимо добавить теги, по которым программа будет искать картинки на сайтах. 
      Минус: бывает виснет, после длительного использования.
    - Wallch - Wallpaper changer. <code bash>sudo aptitude install wallch</code>
    - SunLight: динамические обои, [[http://itshaman.ru/articles/199/planeta-na-rabochem-stole-ili-danamicheskie-oboi-v-linux|Планета на рабочем столе или динамические обои в Linux]]
    - XPlanet: похоже на Sunlight. После банальной установки <code bash>sudo aptitude install xplanet</code> ничего не происходит. Подробности [[http://ubuntuforums.org/showthread.php?t=49463|здесь]].
  - Изменяем положение кнопок в заголовке окна в Ubuntu: [[http://itshaman.ru/articles/163/izmenyaem-polozhenie-knopok-v-zagolovke-okna-v-ubuntu|1]], [[http://habrahabr.ru/blogs/ubuntu/92927/#comment_3632258|2]]
  - [[http://atdot.ch/scr/|Skype Call Recorder]], описание можно почитать [[http://itshaman.ru/articles/161/zapis-skype-razgovorov-v-linux|здесь]].
  - gkrellm для просмотра текущего статуса серверов
  - Если при установке Ubuntu, выбирал "шифрование личного раздела", то конечно, необходимо сделать копию шифровальной фразы (passphrase). Для этого: <code bash>$ ecryptfs-unwrap-passphrase </code> Вас спросят пароль от вашего аккаунта: <code bash>Passphrase: </code> и если пароль был введен верно, то покажет вашу passphrase:<code bash>your_passphrase</code> Эту парольную фразу необходимо где-нибудь сохранить, чтобы, если вам придется прочитать содержимое вашей папки где-нибудь за пределами вашей системы, то вы смогли это сделать, и информация не была бы утеряна.
  - Контроль температуры в Ubuntu: <code bash>sudo apt-get install lm-sensors hddtemp sensors-applet computertemp</code> Ссылки: 
    - [[http://www.lucidtips.com/2009/06/06/monitor-cpu-and-hard-drive-temperatures-on-ubuntu-linux/|Monitor CPU and hard drive temperatures on Ubuntu Linux]]
    - [[http://ubuntuforums.org/showthread.php?t=687688&page=2|CPU temperature]]
  - Управление пакетами: <code bash>aptitude why rpm</code> <code bash>apt-file + apt-cache rdepends</code> <code bash>apt-cache rdepends rpm | sed -n '3,$p' | xargs -n 1 apt-cache policy</code> Источник: http://juick.com/omeh2003/1299587
  - 
  
  


--------------------------------

Устанавливаем нужные модули:
##Защита от DDOS
- На уровне Apache:  `sudo apt-get install libapache2-mod-evasive` Модуль включится, затем нужно будет сделать след. настройки в apache2:

<code>
# added by andyceo
# tuning mod_evasive module
<IfModule mod_evasive20.c>
    DOSHashTableSize 3097
    DOSPageCount 2
    DOSSiteCount 20
    DOSPageInterval 1
    DOSSiteInterval 1
    DOSBlockingPeriod 30
    DOSEmailNotify andyceo@yandex.ru
</IfModule>
</code>

полезные ссылки:  
http://www.lissyara.su/?id=1602  
http://dd0s.blogspot.com/2008/03/flood-ddos-http-moddosevasive.html  
http://blog.mironovs.com/2009/01/zashhita-ot-legkoj-flood-i-ddos-ataki-po-http-protokolu-ispolzuya-mod_dosevasive/  
http://www.linuxcenter.ru/lib/articles/networking/apache_secure.phtml  

- Fail2ban Ссылки:
 - [Fail2ban - интересная вещитца](http://linux16.net/node/267)
 - [Системный метод защиты от перебора паролей в Drupal](http://www.drupal.ru/node/31163)

###APF
1. Качнуть скрипт: `wget http://www.rfxn.com/downloads/apf-current.tar.gz` (можно почитать саму страницу: http://www.rfxn.com/projects/advanced-policy-firewall/)
2. Установить:

<code>
cd ~
wget http://www.r-fx.ca/downloads/apf-current.tar.gz
tar -xvf ./apf-current.tar.gz
cd apf-9.6-5 - заменить версию на свою!
sudo ./install.sh
</code>
3. затем:

<code>
cd ~
удалить apf-9.6-5 - заменить версию на свою!
запустить скрипт:
apf -s
</code>
4. Разершить протокол SSH


(источник: http://adminco.org/2008/11/firewall-dlya-hosting-servera/)


Полезная ссылка по APF: [[http://www.scriptinstallation.in/apf.html|Advanced Policy Firewall (APF)]]





##Установить imap для Atrium
- `sudo aptitude install php5-imap`
- Далее, в файле php.ini проверим, чтобы IMAP загрузился нормально:

<code>
; install APC
extension=apc.so

; install IMAP (for Atrium)
extension=imap.so
</code>

- Затем, перезапускаем веб-сервер: `sudo /etc/init.d/apache2 restart`
- Некоторые утверждают, что на этом этапе - все. Но можно было внести еще настройки:
<code>
[imap]

IMAP c-Client Version => 2004
SSL Support => enabled
Kerberos Support => enabled
</code>

- Источник: http://drupalhigh.onsugar.com/2188455

##Мониторинг дисков HDD S.M.A.R.T.
- Ставим пакет утилит: `sudo apt-get install smartmontools`  
- Посмотреть SMART - статистику: `sudo smartctl --all /dev/hda`





# Баги и проблемы

Отсутствует иконка скайпа в панелях Unity. Решение:

```bash
gsettings get com.canonical.Unity.Panel systray-whitelist
# ['JavaEmbeddedFrame', 'Wine', 'scp-dbus-service', 'Update-notifier'] добавьте Skype:
gsettings set com.canonical.Unity.Panel systray-whitelist "['JavaEmbeddedFrame', 'Wine', 'scp-dbus-service', 'Update-notifier', 'Skype']"
nohup unity --replace &
# или рестарт сеанса
```

Источники:
- http://ubuntuforums.org/showthread.php?t=1861843
- http://korenkov.info/ubuntu-1110-skype-notification-icon
