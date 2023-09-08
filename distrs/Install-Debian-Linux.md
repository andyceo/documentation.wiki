Установка Debian Linux
======================

Актуальная версия: **[debian-12.1.0-amd64-netinst.iso](https://cdimage.debian.org/debian-cd/current/amd64/iso-cd/debian-12.1.0-amd64-netinst.iso)** (SHA-256: `9f181ae12b25840a508786b1756c6352a0e58484998669288c4eec2ab16b8559`)
Оборудование: **Dell XPS 13 9360**


## Предварительные действия

1. Скачать установочный образ и записать его на флешку:

        cp debian-12.1.0-amd64-netinst.iso /dev/sdX

2. Загрузиться с флешки и выбрать пункт меню **Advanced Options/Expert Install**
3. Попадаем в **Debian installer main menu**. Идем по нему сверху вниз, меню может обновится после выбора некоторых пунктов, например, оно обновится при выборе **Load installer components**
4. Перейти к установке


## Установка

- **Choose Language**: Устанавливаем свой язык, место (location), локаль, таймзону
- **Load installer components**
- **Detect network hardware**
- **Configure network** - здесь выбираем hostname. Domain name: lan
- **Set up users and passwords**: Allow login as root? - NO - ввести пользователя и пароль
- **Set up clock** (таймзона здесь)
- **Detect disks**
- **Partition Disks**. Сделать разметку, но пока не устанавливать!
- Выйти в busybox: alt+ctrl+F2
- umount: umount /target/boot/efi/ umount /target/
- **recreate btrfs with desired params**: mkfs.btrfs /dev/mapper/vg-debacteria-system-root
- make subvolumes:
	btrfs su cr /mnt/@
	btrfs su cr /mnt/@home
	btrfs su cr /mnt/@var
	btrfs su cr /mnt/@opt
	btrfs su cr /mnt/@tmp
	btrfs su cr /mnt/@.snapshots
- mount to target: 
    umount /mnt
	mount -o commit=120,compress-force=zstd:15,space_cache=v2,subvol=@ /dev/mapper/<NAME> /target
- create directories to mount subvolumes:
	mkdir /target/home
	var
	opt
	.snapshots
- mount subvolumes:
	mount -o commit=120,compress-force=zstd:15,space_cache=v2,subvol=@.snapshots /dev/mapper/<NAME> /target/.snapshots
    ...
- ctrl+alt+f1 to go back to installer menu
- Hit "**install our base system**" generic kernel, Kernel to install: linux-image-amd64
- **Configure the package manager**: 
- **Select install software**: no automatic updates, only standard system utilities
- Install the Grub boot loader: GRUB installation to the EFI removable… : No
	Update NVRAM: Yes
	os-prober: yes
- Fix /etc/fstab:
- Reboot
- **Install first utilities**: sudo apt install htop mc. After installation: htop: 17 tasks 1 thr 118 kthr 1 running
- Настройка сети в единообразном стиле (пакет ifupdown, Network Manager, systemd. см. https://www.debian.org/doc/manuals/debian-reference/ch05.en.html)
- Установка и настройка SSH
- Установка и настройка Gnome: sudo tasksel и выбрать Gnome
- Gnome: Отключить Suspend, сделать русский язык по умолчанию (в конечном итоге помогла только: export LANGUAGE=ru_RU.UTF-8 в ~/.profile)
- Установить Telegram: sudo apt install telegram-desktop
- Gnome: настроить показ иконок в трее
- Gnome: настроить переключатель языков на Alt+Shift


Ссылки:
- [Installing Debian with BTRFS, Snapper backups and GRUB-BTRFS](https://medium.com/@inatagan/installing-debian-with-btrfs-snapper-backups-and-grub-btrfs-27212644175f)
