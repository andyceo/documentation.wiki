Scanners
========

Сканеры в Linux работают через библиотеку SANE. Есть GUI - XSane.

    sudo apt install sane sane-utils xsane

Потом надо скачать файл прошивки: http://sane-project.org/sane-mfgs.html

Для сканера *Mustek BearPaw 2400 CU Plus* надо скачать прошивку `PS2Dfw2.usb` и положить ее куда-нибудь на диск, например: `/home/andyceo/Apps/gt68xx/PS2Dfw2.usb`.

Теперь, когда прошивка на диске, надо указать ее местоположение в настройках библиотеки sane:

    cat /etc/sane.d/gt68xx.conf | grep -iA 3 'Mustek BearPaw 2400 CU Plus'
    # Autodetect Mustek BearPaw 2400 CU Plus
    usb 0x055f 0x021d
    firmware "/home/andyceo/Apps/gt68xx/PS2Dfw2.usb"

После этого можно подключить (или переподключить: отключить сканер от USB-порта и подключить снова) сканер и пользоваться им.

Также см.:

- https://habr.com/ru/companies/astralinux/articles/863940/
- https://forum.ubuntu.ru/index.php?PHPSESSID=hki93tbgifdll91kjf6tdcugbq&topic=164946.0
