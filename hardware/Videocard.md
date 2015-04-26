  * Узнать название видеокарты в Ubuntu через консоль:

        lspci

  * Узнать в Ubuntu какой видео драйвер использует система:

        lspci -ks `lspci|grep VGA|awk '{print $1}'`

    а также

        grep Matched /var/log/Xorg.0.log

  * Ubuntu ppa для видеокарт Intel: https://launchpad.net/~glasen/+archive/intel-driver 

        sudo add-apt-repository ppa:glasen/intel-driver
        sudo aptitude update
        sudo aptitude install libdrm xserver-xorg-video-intel # это если эти драйвера еще не были установлены.
  * Как вручную добавить видеорежим для монитора? (Источник: [How to set a custom resolution?](http://askubuntu.com/questions/377937/how-to-set-a-custom-resolution))

        cvt 1680 1050 60

        # 1680x1050 59.95 Hz (CVT 1.76MA) hsync: 65.29 kHz; pclk: 146.25 MHz
        Modeline "1680x1050_60.00"  146.25  1680 1784 1960 2240  1050 1053 1059 1089 -hsync +vsync

        sudo xrandr --newmode "1680x1050_60.00"  146.25  1680 1784 1960 2240  1050 1053 1059 1089 -hsync +vsync

        sudo xrandr --addmode VGA-0 "1680x1050_60.00"


### Эксперимент от 26.04.2015

1. Создал файл `/etc/modprobe.d/kvm.conf` и в нем написал:

        options kvm allow_unsafe_assigned_interrupts=1

2. В файле `/etc/default/grub`, обновил параметр GRUB_CMDLINE_LINUX_DEFAULT:

        GRUB_CMDLINE_LINUX_DEFAULT="quiet intel_iommu=on vfio_iommu_type1.allow_unsafe_interrupts=1 rootdelay=10 scsi_mod.scan=sync"

    Было:

        GRUB_CMDLINE_LINUX_DEFAULT="quiet intel_iommu=on"

    Запустил `update-grub`

3. В файл `/etc/initramfs-tools/modules` добавил строчку:

        pci_stub ids=10de:0fd2

    Потом запустил `update-initramfs -u`

4. Создал с муками виртуальную машину с чипсетом Q35

5. Установил в нее Windows 7 Ultimate 64 bit

6. Поставил паравиртуальные драйвера для сети, balloon

7. Скачал драйвер с сайта NVIDIA. Провел некоторые подготовительные действия: см. http://club.dns-shop.ru/expert/330983/ Установил драйвер.

    Однако, после установки, показывает: недостаточно свободных ресурсов, код 12.


Дальше нужно экспериментировать с vfio-vga: https://bbs.archlinux.org/viewtopic.php?id=162768

Источники:

  - http://ubuntovod.ru/instructions/probros-videokarty-v-kvm-iz-pod-ubuntu.html
  - https://pve.proxmox.com/wiki/Pci_passthrough