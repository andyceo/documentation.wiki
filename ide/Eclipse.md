====== Oracle в Eclipse ======

Using the Eclipse Update Manager
You use the Eclipse Update Manager for Eclipse 3.5 Galileo SR1 as follows:

Select Help > Install New Software.
Click Add to add a new update site.
In the Add Site dialog, enter the location as http://download.oracle.com/otn_software/oepe/galileo, and then click OK.
Select Oracle Enterprise Pack for Eclipse, verify that all of the subcomponents are selected, and then click Next.
Confirm information presented in the Install Details, and then click Finish.

Источник: http://download.oracle.com/docs/cd/E15315_06/help/oracle.eclipse.tools.common.doc/html/install.html

====== Drupal Hooks in Eclipse ======

Очень полезный модуль для Drupal, позволяющий засунуть шаблоны хуков в Eclipse. Нужно для начала скачать кое-какую приблуду. В общем, вся информация на этой странице: http://drupal.org/project/eclipse

====== Git в Eclipse ======

  - Зайти в центр загрузок нового ПО: Help / Install New Software
  - Добавить новый сайт репозитория, с которого будет браться Git: http://download.eclipse.org/egit/updates
  - Отметить галочками нужные компоненты и продолжить.

**Источники:** 

  * http://www.eclipse.org/egit/download/
  * http://svdev.ru/blog/git-as-eclipse-plugin/
  
  
====== ZendDebug в Eclipse ======

Ставим ZendDebug:

  - Скачать библиотеку http://www.zend.com/en/download/154 (эту ссылку можно найти здесь: http://www.zend.com/en/products/studio/downloads)
  - Извлечь из скачанного архива подходящую библиотеку ''.so'' и располагаем в какой-нибудь директории. Например, в (/usr/lib/php5/20090626)
  - Теперь настраиваем php.ini-файлы - можно в директории /etc/php5/conf.d/zd.ini следующего содержания:<code apache2>
zend_extension = /usr/lib/php5/20090626/ZendDebugger.so
zend_debugger.allow_hosts=127.0.0.1/32
zend_debugger.expose_remotely=always
</code>
  - Перезапускаем Apache2
  - запускаем phpinfo() и убеждаемся, что ZendDebug включен и работает.
  - также надо скопировать из ранее скачанного архива файл dummy.php в корень исследуемого сайта. (это нужно для только для теста или вообще этот файл там должен быть всегда, пока включен дебаггер???)

дальше уже настраиваем Eclipse:

  - сначала, используем внешний браузер вместо встроенного, для удобной работы с сайтом. Это можно сделать в Preferences->General->Web Browser
  - preferences -> php -> debug: debugger: по умолчанию, server: надо прописать домен сайта (и порт)
  - потом надо создать debug configuration: кликнуть на треугольничек жука, выпадет окно debug configuration: выбрать php web page, там создать новую конфигурацию.
  - в ней выбрать исследуемый файл (обычно index.php) и проверить корректность пути до него.
  - Нажать дебаг
  - дальше все понятно


Полезные ссылки:
  - http://www.zend.com/en/community/pdt
  - http://forums.zend.com/viewtopic.php?f=59&t=962
  - http://www.thierryb.net/pdtwiki/index.php?title=Using_PDT_:_Installation_:_Installing_the_Zend_Debugger
  
====== Работа в Eclipse с удаленными файлами ======

Протестировано в Ubuntu 10.10

  - Добавляем в список сайтов-источников приложений сайт плагина Remote System Explorer: идем в //Window->Preferences->Install/Update->Available Software Sites//, выбираем в списке адрес http://download.eclipse.org/dsdp/tm/updates/3.0 (это адрес плагина Target Management 3.0 Update Site) и нажимаем кнопку Enable
  - После этого, идем в //Help->Install New Software//, в списке выбираем вышеприведенный URL, выбираем в списке TM and RSE 3.1.1 и отмечаем следующие компоненты и устанавливаем:
    * Remote System Explorer End-User Runtime
    * RSE Core
    * RSE DStore Services
    * RSE FTP Service
    *  RSE Local Services
    * RSE SSH Services
    * RSE Telnet Service
    * RSE Terminals UI
    * Target Management Terminal
  - После этого выбираем новую перспективу: //Window->Open Perspective->Other->Remote System Explorer//
  - Выбираем Remote Systems: добавляем свою систему, сохраняем логин-пароль
  - Переходим на удаленной системе в нужную директорию, жмем на директории Create Remote Project.

Все!

Источник: http://www.venukb.com/2007/06/06/how-to-browse-remote-files-in-eclipse-ide/

??? Ставим плагин для работы по протоколу sftp: http://www.jcraft.com/eclipse-sftp/

====== Настройка Eclipse для работы с Drupal ======

http://drupal.org/node/75242#PDT
