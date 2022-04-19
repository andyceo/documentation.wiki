## Acer Liquid S100

Как сделать adhoc wifi ?

Adding your ad-hoc SSID in Settings->Wireless & Network, then do the following modification in data/misc/wifi/wpa_supplicant.conf:

1)Add
ap_scan=2
at the beginning.
2)Locate the "network" section corresponded to your ad-hoc network, add "mode=1" in that section.
3)If the previous two steps don't solve the problem, try adjust the priority of the ad-hoc network to the highest: make sure "priority=1" in its network section, and modify other sections' priorities sequentially.


Раньше файл wpa_supplicant.conf назывался wpa.conf


## Asus ZenFone Laser 

ASUS_Z00ED

ZE500KL

- [Asus ZenFone 2 Laser ZE550KL - Прошивка CyanogenMod](http://4pda.ru/forum/index.php?showtopic=733580)
- [Information: Asus Zenfone 2 Laser (720p) ("Z00L")](https://wiki.cyanogenmod.org/w/Z00L_Info) - информация о Asus Zenfone на сайте Cyanogenmod.org
- [Asus support for ZE500KL](http://www.asus.com/us/supportonly/ASUS%20ZenFone%202%20Laser%20(ZE500KL)/HelpDesk_Download/)
- [Root for ZE500KL and ZE500KG: XDA Forum](http://forum.xda-developers.com/zenfone-2-laser/general/wip-finding-to-root-ze500kl-t3223797)


### Прошивка

1. Заходим на [страницу сборок](http://download.cyanogenmod.org/?type=nightly&device=Z00L) и выкачиваем версию от 22.03.2016. Должно быть скачано два файла:
    - Recovery: `cm-13.0-20160322-NIGHTLY-Z00L-recovery.img`
    - Сама прошивка: `cm-13.0-20160322-NIGHTLY-Z00L.zip`
    
2. Качаем [кастомное рекавери TWRP для Z00L](https://dl.twrp.me/Z00L/). Должен быть скачан файл:
    - `twrp-3.0.0-1-Z00L.img`

3. Логинимся на сайт 4pda, и качаем [официальный разблокировщик загрузчика](http://4pda.ru/forum/index.php?act=attach&id=7286778&dlsess=461b08fd7032ee3a1e2b851f3684b993)

4. 


## Samsung Galaxy S3 (GT-I9300) и Cyanogenmod 13 (Android 6)

В этом разделе описывается, как установить Cyanogenmod на телефон Samsung Galaxy S3 (GT-I9300) в операционной системе Ubuntu 14.04.


### Установка recovery

1. Установить Heimdall - пакет для взаимодействия с универсальным загрузчиком Samsung. Либо с [официального сайта](http://glassechidna.com.au/heimdall/#downloads), либо из пакетов:

        sudo aptitude install heimdall-flash

2. Скачать recovery. В данном случае, будем использовать [TWRP on Samsung Galaxy S3 (GT-I9300)](https://twrp.me/devices/samsunggalaxys3internationalexynos.html)

3. Выключить телефон и подсоединить USB-кабель в компьютер, но не в телефон.

4. Загрузить телефон в режим "загрузки". Удерживать **Home, Громкость вниз, и Вкл** (**Home, Volume Down & Power**). Принять отказ от ответственности. Затем, вставить USB-кабель в телефон.

5. На компьютере, запустить следующую команду, находясь в папке со скачанным recovery:

        sudo heimdall flash --RECOVERY recovery.img --no-reboot
        
6. После того, как загрузка recovery завершена, выньте кабель из телефона и сразу же перезагрузитесь в recovery, зажимая **Home, Громкость вверх, и Вкл** (**Home, Volume Up & Power**).

7. После загрузки в TWRP, разрешаем модифицировать системный раздел, и выбираем в настройках русский язык.


Ссылки, используемые в инструкции:

- [Heimdall Suite](http://glassechidna.com.au/heimdall/#downloads)
- [TWRP on Samsung Galaxy S3 (GT-I9300)](https://twrp.me/devices/samsunggalaxys3internationalexynos.html)


### Установка cyanogenmod из recovery TWRP

1. Создадим резервную копию раздела EFS и рабочей версии прошивки:

    Восстановление -> Выбрать все разделы, кроме кеша.
    
    Отдельно создать бэкап EFS-раздела (выбрать только его)
    
2. Очистить все разделы:

    Очистка -> Выбрать все, кроме USB OTG

3. Установить на компьютере Android Debug Bridge, adb:

        sudo aptitude install android-tools-adb

4. Скачать нужную версию прошивки со [страницы закачек](http://download.cyanogenmod.org/?device=i9300), например:

        wget http://download.cyanogenmod.org/get/jenkins/159617/cm-13.0-20160427-NIGHTLY-i9300.zip
        
5. Скачать nano-вариант приложений Google Apps, выбираем ARM-32bit, для Android 6, вариант nano:

        wget https://github-cloud.s3.amazonaws.com/releases/35777460/139d058a-0c35-11e6-829c-762be204c6e0.zip?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAISTNZFOVBIJMK3TQ%2F20160427%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=20160427T103217Z&X-Amz-Expires=300&X-Amz-Signature=4a144882a2ec0c363f0fecf468c355ae29a044db8e6a46a1bcff9d0557ba320b&X-Amz-SignedHeaders=host&actor_id=0&response-content-disposition=attachment%3B%20filename%3Dopen_gapps-arm-6.0-nano-20160427.zip&response-content-type=application%2Foctet-stream

6. Загрузить скачанную прошивку во внутреннюю память устройства:

        adb push cm-13.0-20160427-NIGHTLY-i9300.zip /sdcard/
        
7. Загрузить скачанные Google Apps в телефон:

        adb push open_gapps-arm-6.0-nano-20160427.zip /sdcard/
        
6. Выбрать раздел "Установка" в TWRP, найти файл /sdcard/cm-13.0-20160427-NIGHTLY-i9300.zip и прошить cyanogenmod

7. Затем прошить Google Apps

8. Перезагрузиться: выбрать Перезагрузка -> Система. На этом все!

Ссылки:

- [How to Install CyanogenMod on the Samsung Galaxy S III (International) ("i9300")](https://wiki.cyanogenmod.org/w/Install_CM_for_i9300)
- http://4pda.ru/forum/index.php?showtopic=710549
- http://4pda.ru/forum/index.php?showtopic=710549&st=3520#entry46898640
- https://download.cyanogenmod.org/?type=nightly&device=i9300
- https://download.cyanogenmod.org/?device=i9300
- https://wiki.cyanogenmod.org/w/Google_Apps#Daownloads
- https://wiki.cyanogenmod.org/w/I9300_Info


### Включим рута на Cyanogenmod 13 (Android 6)

- Settings » About phone » Tap seven times on Build number.
- Go back to Settings main menu and now you can see Developer options
- Now open Developer options
- Look for Root access setting, and set it Apps and ADB or Apps only orADB only, as per your need.


## Разное

Можно перекачивать файлы с телефона на комп через USB без GUI.

Порядок нарушен! Читать сначала тут:

    sudo apt-get install jmtpfs
    jmtpfs -h
    sudo mkdir /media/myphone
    sudo jmtpfs /media/myphone -o uid=1000,gid=1000,allow_other
    jmtpfs -l
    sudo umount /media/myphone
    fusermount -u /media/myphone


## Android Studio

Устанавливаем из snap

Хранит свои файлы:

- .config/Google/AndroidStudio2021.1
- .local/share/Google/AndroidStudio2021.1
- .cache/Google/AndroidStudio2021.1
