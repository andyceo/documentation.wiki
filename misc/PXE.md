Вообще, PXE - это загрузка с помощью прошивки сетевой карты без использования локальных носителей данных (флешек, дисков). Для организации загрузки системы в PXE используются протоколы IP, UDP, BOOTP и TFTP. 

1. Поставить на какой-либо сервер tftp
2. DHCP (настроить чтобы выдал адрес tftp-сервера)


## Разворачивание мультизагрузочной сетевой конфигурации

Требуется:

- Web-server or nfs
- TFTP server
- DHCP server

Последовательность установки:

- Создадим папку, куда будем монтировать или просто копировать содержимое инсталляционных дисков:

        sudo mkdir -p /srv/install

- Создадим там структуру каталогов для размещения/монтирования файлов с загрузочных дисков

- Ставим NFS сервер:

        sudo apt-get -y install nfs-kernel-server

    Прописываем ему открыть на чтение папку с образами дисков:

        sudo nano /etc/exports
        # add following line:
        # /srv/install                  10.10.1.0/24(ro,async,no_root_squash,no_subtree_check) 

    И перечитаем конфигурацию:

        sudo exportfs -a

- Ставим tftpd-hpa из докер-контейнера
- Создаем там следующую структуру папок и файлов-загрузчиков, скопированных из проекта syslinux и pxelinux ...

- Ставим DHCP, если он стоит у вас на роутере и роутер - OpenWRT, а сервер - `dnsmasq`, то прописываем в файл `/etc/dnsmasq.conf`:

        enable-tftp
        dhcp-boot=pxelinux.0,NAME_OF_YOUR_EXTERNAL_TFTP,IP_OF_YOUR_EXTERNAL_TFTP

    где NAME_OF_YOUR_EXTERNAL_TFTP - доменное имя вашего внешнего TFTP сервера, IP_OF_YOUR_EXTERNAL_TFTP - айпи-адрес вашего внешнего TFTP-сервера и перезагружаем его:

        killall dnsmasq
        /etc/init.d/dnsmasq start

- Настраиваем tftp конфигурационное меню, чтобы отображать/грузить нужные образы. Не забываем скопировать их загрузчики и расшарить в папке NFS, которую опубликовали ранее.

Источники:

- [PXEInstallMultiDistro](https://help.ubuntu.com/community/PXEInstallMultiDistro) (основная инструкция, работает с NFS)
- [How to install PXE Server on Ubuntu 16.04](https://www.ostechnix.com/how-to-install-pxe-server-on-ubuntu-16-04/) (работает с web-сервером)


### Ссылки

- [PXE-Boot from OpenWRT](https://wiki.openwrt.org/doc/howto/tftp.pxe-server)
- [PXE (archlinux)](https://wiki.archlinux.org/index.php/PXE_(%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9)) - !
- [PXE (xgu)](http://xgu.ru/wiki/PXE) - !
- [Загрузка компьютера по сети с практически любого образа диска](http://www.oszone.net/3530/) - старая статья, для Windows
- [Введение в загрузку по сети и Etherboot](https://www.opennet.ru/docs/HOWTO-RU/Diskless-HOWTO/x606.html)
- [Загрузочный сервер — как загрузочная флешка, только сервер и по сети](https://habrahabr.ru/company/serverclub/blog/250549/)
- [Установка Ubuntu по сети](http://help.ubuntu.ru/wiki/%D1%83%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BA%D0%B0_ubuntu_%D0%BF%D0%BE_%D1%81%D0%B5%D1%82%D0%B8)

Не читал:

- [Руководство по сетевой загрузке предустановочной среды Windows (WinPE)](https://habrahabr.ru/post/258717/)
- [Загрузка по сети (PXE/UEFI PXE)](http://adminpe.ru/boot-pxe-uefi/)
- [Red Hat Enterprise Linux 4: Руководство по системному администрированию: Глава 3. Установка по сети с применением PXE](http://www.rhd.ru/docs/manuals/enterprise/RHEL-4-Manual/sysadmin-guide/ch-pxe.html)
- [https://www.opennet.ru/docs/HOWTO-RU/Diskless-HOWTO/x606.html](https://habrahabr.ru/post/164147/)
- [Приватность: рождение и смерть. 3000 лет истории приватности в картинках](https://habrahabr.ru/company/parallels/blog/348922/)
