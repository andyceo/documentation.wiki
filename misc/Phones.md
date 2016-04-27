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


## Samsung Galaxy S3 (GT-I9300)

1. Установить Heimdall - пакет для взаимодействия с универсальным загрузчиком Samsung

2. Скачать recovery. В данном случае, будем использовать [TWRP 3.0.2](https://dl.twrp.me/i9300/twrp-3.0.2-0-i9300.img.html)

3. Выключить телефон и подсоединить USB-кабель в компьютер, но не в телефон.

4. Загрузить телефон в режим "загрузки". Удерживать Home, Громкость вниз, и Вкл. Принять отказ от ответственности. Затем, вставить USB-кабель в телефон.

5. 

Ссылки:

- [How to Install CyanogenMod on the Samsung Galaxy S III (International) ("i9300")](https://wiki.cyanogenmod.org/w/Install_CM_for_i9300)

- http://4pda.ru/forum/index.php?showtopic=710549
- http://4pda.ru/forum/index.php?showtopic=710549&st=3520#entry46898640
- https://download.cyanogenmod.org/?type=nightly&device=i9300
- https://download.cyanogenmod.org/?device=i9300
- https://wiki.cyanogenmod.org/w/Google_Apps#Daownloads
- https://wiki.cyanogenmod.org/w/Install_CM_for_i9300
- https://wiki.cyanogenmod.org/w/I9300_Info