Установка Arch Linux
====================

Актуальная версия: **archlinux-2026.12.01** ([страница загрузки](https://archlinux.org/download/), SHA-256: `f8afaefe7db7f33017f6b510526f565867b4482977c68e8b2d3b6471f274f468`)
Оборудование: инструкция применима к любому ноутбуку с UEFI; особенности конкретной модели — в разделе «Особенности»


## Введение

Система устанавливается вручную из командной строки по официальному ISO (графического установщика в Arch нет):

- только **UEFI**-загрузка, GPT-разметка диска;
- на диске два раздела: **EFI** (FAT32, 512 MiB, монтируется в `/boot`) и **LVM2** (остальное место — томами потом можно гибко управлять без переустановки);
- **BTRFS** на LVM с субвольюмами: `@rootfs` (root), `@home`, сжатие zstd;
- загрузчик **GRUB** (UEFI) с плагином **grub-btrfs** — субволюмы и снапшоты показываются в меню загрузки;
- сеть: **NetworkManager** (Wi-Fi и провод), **Bluetooth**, по желанию **Tor**;
- после базовой установки ставится десктоп **Gnome** (из группы пакетов `gnome`).


## Предварительные действия

1. Скачать установочный образ, сверить контрольную сумму (`sha256sums.txt` на странице загрузки) и записать его на флешку. В образе уже есть базовая система, после загрузки установка идёт по сети, и флешка больше не нужна. [USB flash installation medium](https://wiki.archlinux.org/title/USB_flash_installation_medium)

        dd bs=4M if=archlinux-2026.12.01-x86_64.iso of=/dev/sdX conv=fsync oflag=direct status=progress

2. Загрузиться с флешки и выбрать пункт меню **Arch Linux install medium (x86_64)**.


## Установка

1. Keymap — при необходимости установить русскую раскладку в консоли live-окружения (сделать постоянной — шаг 12). [Keyboard configuration](https://wiki.archlinux.org/title/Keyboard_configuration)

        localectl list-keymaps
        loadkeys ru

2. Internet connection — Wi-Fi через `iwctl` (wpa_supplicant). [Wpa_supplicant — Wi-Fi](https://wiki.archlinux.org/title/Wpa_supplicant#wi-Fi)

        ip link
        iwctl
            device list
            station <DEVICE> scan
            station <DEVICE> get-networks
            station <DEVICE> connect <SSID>
        # для защищённой сети:
        iwctl station <DEVICE> connect <SSID> --passphrase <пароль>
        ping ya.ru -c 2

3. NTP — синхронизировать часы в live-окружении (после установки этим займётся `systemd-timesyncd`, шаг 20). Не обновляет время в аппаратных часах RTC! [Time](https://wiki.archlinux.org/title/Time)

        timedatectl set-ntp true

4. Разметка — GPT, два раздела: EFI System (512 MiB) и Linux LVM (остаток диска). При переустановке сначала очистить сигнатуры с диска. [Disk partitioning](https://wiki.archlinux.org/title/Disk_partitioning), [EFI system partition](https://wiki.archlinux.org/title/EFI_system_partition)

        lsblk                   # определить диск (допустим это /dev/nvme0n1)
        wipefs -a /dev/nvme0n1  # стирает все известные сигнатуры с диска целиком (не с раздела, на разделе он ничего полезного не сделает)
        fdisk /dev/nvme0n1
        # n — раздел 1: 512 MiB, затем t → ef (EFI System)
        # n — раздел 2: остальное место, затем t → 8e (Linux LVM)
        # w — записать таблицу разделов

5. LVM и BTRFS — создать physical volume, volume group и logical volume, отформатировать его в BTRFS (по желанию — поверх LUKS-шифрования). Если LVM не нужен, шаги с ним можно пропустить. [LVM](https://wiki.archlinux.org/title/LVM), [Dm-crypt](https://wiki.archlinux.org/title/Dm-crypt), [Btrfs — Creation](https://wiki.archlinux.org/title/Btrfs#Creation)

        mkfs.vfat -F 32 /dev/nvme0n1p1
        pvcreate /dev/nvme0n1p2
        vgcreate vg0 /dev/nvme0n1p2
        lvcreate -l 100%FREE -n root vg0
        mkfs.btrfs /dev/mapper/vg0-root

6. Субволюмы — смонтировать файловую систему, создать субволюмы, отмонтировать и смонтировать заново: корень — из субволюма `@rootfs`, остальные — в соответствующие каталоги. [Btrfs — Subvolumes](https://wiki.archlinux.org/title/Btrfs#Subvolumes)

        mount /dev/mapper/vg0-root /mnt
        btrfs subvolume create /mnt/@rootfs
        btrfs subvolume create /mnt/@home
        umount /mnt

        # монтируем корневую файловую систему (subvolume @rootfs)
        mount -o commit=120,compress=zstd:15,space_cache=v2,subvol=@rootfs /dev/mapper/vg0-root /mnt

        # создадим каталог для монтирования остальных субволюмов
        mkdir /mnt/{boot,home}

        # монтируем /home (subvolume @home)
        mount -o commit=120,compress=zstd:15,space_cache=v2,subvol=@home /dev/mapper/vg0-root /mnt/home

        # монтируем EFI-раздел, созданный в пп. 4-5
        mount /dev/nvme0n1p1 /mnt/boot

7. Базовые пакеты — минимум для загрузки: `base`, ядро `linux`, `linux-firmware` для оборудования, плюс `nano` и микрокод CPU (`intel-ucode` для Intel, `amd-ucode` для AMD). Всё остальное ставится после загрузки. [Pacstrap](https://wiki.archlinux.org/title/Pacstrap)

        pacstrap /mnt base linux linux-firmware nano intel-ucode btrfs-progs

8. fstab и crypttab — сгенерировать записи для всех смонтированных файловых систем; при LUKS — запись разблокировки (systemd по ней сам сгенерирует юнит). [Fstab](https://wiki.archlinux.org/title/Fstab), [Dm-crypt — System configuration](https://wiki.archlinux.org/title/Dm-crypt/System_configuration)

        genfstab -U /mnt >> /mnt/etc/fstab
        nano /mnt/etc/fstab    # проверить записи субволюмов

        # при LUKS — добавить в /mnt/etc/crypttab (UUID: cryptsetup luksUUID /dev/mapper/vg0-root):
        # cryptroot UUID=<UUID> none luks

9. Chroot — продолжить дальнейшую настройку уже в новой системе (`-S` — chroot от systemd). [Chroot](https://wiki.archlinux.org/title/Chroot)

        arch-chroot -S /mnt

10. Timezone — в chroot `timedatectl set-timezone` не сработает (`systemd` ещё не запущен как init, нет D-Bus), таймзону задают ссылкой на `/usr/share/zoneinfo` (это ровно то, что делает `timedatectl set-timezone`). [Time](https://wiki.archlinux.org/title/Time)

        ln -sf /usr/share/zoneinfo/<Region>/<City> /etc/localtime
        # например: ln -sf /usr/share/zoneinfo/Europe/Moscow /etc/localtime
        hwclock --systohc  # записывает текущее системное время в железные RTC-часы (BIOS/UEFI). Записывается как UTC

11. Locale — раскомментировать нужные UTF-8 локали, сгенерировать и записать LANG. [Locale](https://wiki.archlinux.org/title/Locale)

        nano /etc/locale.gen  # раскомментировать ru_RU.UTF-8 UTF-8 для поддержки русской локали
        locale-gen  # собирает данные локали (кодировки, формат дат/чисел, сортировка, перевод системных сообщений) в /usr/lib/locale/. Без этого «локаль» — просто строка, данных для неё нет
        echo "LANG=en_US.UTF-8" > /etc/locale.conf  # дефолтная переменная окружения LANG для всей системы. Попадает в окружение любой сессии — и TTY, и графической

12. Keymap — сделать раскладку консоли постоянной (только если выполнялся шаг 1). [Keyboard configuration](https://wiki.archlinux.org/title/Keyboard_configuration)

        echo "KEYMAP=ru" > /etc/vconsole.conf

13. Hostname — имя системы (используется также в `/etc/hosts`). [Hostname](https://wiki.archlinux.org/title/Hostname)

        echo <HOSTNAME> > /etc/hostname

14. Hosts — привязать hostname к `127.0.1.1`. [Hosts file](https://wiki.archlinux.org/title/Hosts_file)

        nano /etc/hosts

        127.0.0.1       localhost
        ::1             localhost
        127.0.1.1       <HOSTNAME>.localdomain    <HOSTNAME>

15. Пароль root — вики рекомендует его задать (вход после установки - именно в root, потом только создать обычного пользователя - в этой инструкции пользователь создается до перезагрузки в шаге 19); повседневные задачи — под обычным пользователем с sudo (шаг 19). [Users and groups](https://wiki.archlinux.org/title/Users_and_groups)

        passwd

16. Остальные популярные и полезные на ноутбуке пакеты (без графического окружения) — LVM, загрузчик с btrfs-плагином, сеть (NetworkManager + applet, Wi-Fi), `os-prober` для dual-boot с Windows, инструменты и утилиты. ВНИМАНИЕ: старого пакета `bluetooth` больше нет — он переименован в `bluez` + `bluez-utils`. По желанию: `tor`, `snapper`. [NetworkManager](https://wiki.archlinux.org/title/NetworkManager), [Bluetooth](https://wiki.archlinux.org/title/Bluetooth), [grub-btrfs](https://github.com/Antynea/grub-btrfs)

        pacman -S lvm2 grub grub-btrfs efibootmgr base-devel linux-headers \
            networkmanager wpa_supplicant dialog \
            os-prober mtools dosfstools reflector git \
            bluez bluez-utils xdg-utils xdg-user-dirs \
            htop mc bash-completion

17. Настройка initramfs — хук `lvm2` в `/etc/mkinitcpio.conf` выключен по умолчанию, а для корневой файловой системы на LVM он нужен: добавить его (должен идти до `systemd`) и перегенерировать initramfs. Аналогично, для поддержки LUKS нужно добавить `sd-encrypt`. [Mkinitcpio](https://wiki.archlinux.org/title/Mkinitcpio)

        nano /etc/mkinitcpio.conf
        # HOOKS=(base udev autodetect microcode kbd block lvm2 sd-encrypt filesystems fsck)

        mkinitcpio -P

18. Настройка GRUB — установить в ESP (в нашем случае `/boot`) и сгенерировать конфигурацию. В `--bootloader-id` не должно быть пробелов — некоторые firmware с ними не справляются. С плагином `grub-btrfs` субволюмы и снапшоты добавляются в меню автоматически. При LUKS: в `GRUB_CMDLINE_LINUX` в `/etc/default/grub` добавить строку ``, иначе initramfs не знает, что разблокировать, и пароль не спросит (сам GRUB пароль не спрашивает — все файлы загрузки на не зашифрованном `/boot`, пароль запросит initramfs). Для dual-boot с Windows: поставить в `/etc/default/grub` строку `GRUB_DISABLE_OS_PROBER=false` и повторно выполнить `grub-mkconfig`. [GRUB](https://wiki.archlinux.org/title/GRUB)

        grub-install --target=x86_64-efi --efi-directory=/boot --bootloader-id=Arch
        grub-mkconfig -o /boot/grub/grub.cfg

19. Обычный пользователь — с группой `wheel` (она даёт sudo). [User configuration](https://wiki.archlinux.org/title/User_configuration)

        useradd -mG wheel andyceo
        passwd andyceo
        EDITOR=nano visudo    # раскомментировать %wheel ALL=(ALL:ALL) ALL

20. Службы — включить сеть, Bluetooth и синхронизацию времени при загрузке. [Systemd](https://wiki.archlinux.org/title/Systemd)

        systemctl enable NetworkManager
        systemctl enable bluetooth
        systemctl enable systemd-timesyncd
        # systemctl enable tor    # если установлен tor

21. Перезагрузка — выйти из chroot, отмонтировать всё и перезагрузиться. [Installation guide — Reboot](https://wiki.archlinux.org/title/Installation_guide#Reboot)

        exit
        umount -R /mnt
        reboot


## После установки:

1. Подключиться к WiFi: `nmtui` (идёт в составе NetworkManager); в Gnome applet сети уже есть в верхней панели. [NetworkManager](https://wiki.archlinux.org/title/NetworkManager)
2. Установить Gnome — ставится теперь из группы пакетов `gnome` (метапакета `gnome` больше не существует). [GNOME](https://wiki.archlinux.org/title/GNOME)

        pacman -S -g gnome

3. Включить GDM (дисплей-менеджер Gnome). [GNOME — Starting](https://wiki.archlinux.org/title/GNOME#Starting)

        systemctl enable gdm

4. Установить приложения:

        pacman -S firefox vlc gparted smartmontools

5. Поправить настройку `faillock`: `/etc/security/faillock.conf`: `deny = 5`, иначе слишком часто блокирует логин пользователя и `sudo`


## Особенности

- Аппаратные: BIOS ноутбука **Dell XPS 13 9360** не видит NVRAM-запись GRUB в меню загрузки. Решение — установить GRUB в UEFI «fallback»-путь `\EFI\BOOT\BOOTX64.EFI` (на FAT32 регистр не важен — это то же самое, что создать `boot/bootx64.efi`):

        grub-install --target=x86_64-efi --efi-directory=/boot --removable
        grub-mkconfig -o /boot/grub/grub.cfg

  Или символьной ссылкой на уже установленный загрузчик:

        ln -s /boot/EFI/Arch/grubx64.efi /boot/EFI/BOOT/BOOTX64.EFI

  Подробнее: раздел *Default/fallback boot path* в [GRUB](https://wiki.archlinux.org/title/GRUB).

- Тоже для **Dell XPS 13 9360**: BIOS не передаёт параметры загрузки ядру (EFISTUB не грузится) — загрузчик UEFI (GRUB) обязателен. [Dell XPS 13 (9360)](https://wiki.archlinux.org/title/Dell_XPS_13_%289360%29)
- Настроить Gnome (см. [Gnome](../de/Gnome.md))


## Восстановление системы с USB-флешки

- загрузиться с флешки
- интернет: `iwctl station <DEVICE> connect <SSID> --passphrase <пароль>`
- при LUKS — открыть зашифрованный LVM-том (та же команда, что на шаге 5): `cryptsetup open /dev/mapper/vg0-root cryptroot`
- подмонтировать корневую файловую систему в `/mnt` и всё что необходимо (см. `/etc/fstab`):

        mount -o commit=120,compress=zstd:15,space_cache=v2,subvol=@rootfs /dev/mapper/vg0-root /mnt  # при LUKS — /dev/mapper/cryptroot
        # примонтировать /boot

- сделать подмонтированную файловую систему основной: `arch-chroot -S /mnt`
- заняться восстановлением:

        # обновить и переустановить пакеты что изменились
        pacman -Syu

        # обновить и переустановить ядро linux (обязательно!)
        pacman -Syu linux

        # внимательно смотреть на ошибки, которые выдает pacman!
        # если используется btrfs, то при исчерпании места файлы при обновлении могут быть нулевой длины!


## Ссылки

- [Installation guide](https://wiki.archlinux.org/title/Installation_guide)
- [Btrfs](https://wiki.archlinux.org/title/Btrfs)
- [LVM](https://wiki.archlinux.org/title/LVM)
- [GRUB](https://wiki.archlinux.org/title/GRUB)
- [GNOME](https://wiki.archlinux.org/title/GNOME)
- [NetworkManager](https://wiki.archlinux.org/title/NetworkManager)
- [USB flash installation medium](https://wiki.archlinux.org/title/USB_flash_installation_medium)
- [Dell XPS 13 (9360)](https://wiki.archlinux.org/title/Dell_XPS_13_%289360%29)
- [XPS 13 (9360): UEFI not finding a bootable system](https://askubuntu.com/questions/731931/uefi-not-finding-a-bootable-system-on-xps13)
- https://www.youtube.com/watch?v=Xynotc9BKe8
