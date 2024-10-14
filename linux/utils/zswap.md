zswap
=====

`zswap` это легковесный кеш для swap-страниц. Работает только при наличии хотя бы одного физического swap-устройства и является по сути кешем перед ним.

По умолчанию в Arch включен, в Debian и Ubuntu выключен.

Проверить текущую конфигурацию:

    grep -r . /sys/module/zswap/parameters/

Проверить статистику:

    sudo grep -r . /sys/kernel/debug/zswap

Можно включить/выключить (используйте 1/0) модуль в рантайме (действует до первой перезагрузки):

    echo 1 > /sys/module/zswap/parameters/enabled

Самый простой способ включить этот модуль на постоянной основе это прописать его при запуске Linux:

	# cat /etc/default/grub | grep GRUB_CMDLINE_LINUX_DEFAULT
	GRUB_CMDLINE_LINUX_DEFAULT="quiet zswap.enabled=1 zswap.compressor=zstd zswap.max_pool_percent=20 zswap.zpool=zsmalloc zswap.shrinker_enabled=1"

И затем пересоздать конфигурацию Grub: `sudo update-grub`

В Debian, нужно сначала добавить модули `zstd` и `zsmalloc` в `/etc/initramfs-tools/modules` и перегенировать `initramf`: `sudo update-initramfs -u`. NB! Возможно стоит использовать путь `/etc/modules-load.d/zswapmodules.conf`, где перечислить модули так же и не трогать файл `initramfs`

- zbud: 1.7
- z3fold: 2.7
- zsmalloc: в ядрах после 6.3 был добавлен аллокатор [`zsmalloc`](https://docs.kernel.org/mm/zsmalloc.html). Предполагается что он работает хорошо в условиях нехватки памяти и сохраняет больше памяти (принят по умолчанию в Arch), сжимает 3:1-5:1-7:1-12:1 - лучше чем все остальное, после патчей в `zsmalloc`.

Также можно использовать systemd.


## Ссылки:

- [zswap - Wikipedia](https://en.wikipedia.org/wiki/Zswap)
- [zswap - ArchWiki](https://wiki.archlinux.org/title/Zswap)
- [Zswap - Debian Wiki](https://wiki.debian.org/Zswap)
- [Zswap - LinuxReviews](https://linuxreviews.org/Zswap)
- [Is increasing the max_pool_percent parameter for zswap a smart idea to combine concepts of zram and zswap to increase memory and decrease disk usage?](https://unix.stackexchange.com/questions/707108/is-increasing-the-max-pool-percent-parameter-for-zswap-a-smart-idea-to-combine-c): некоторая информация о недавних (2024) патчах в `zsmalloc` и улучшении работы в связи с этим
- [zswap on Linux kernel docs](https://docs.kernel.org/admin-guide/mm/zswap.html)
- [The zswap compressed swap cache](https://lwn.net/Articles/537422/): статья от разработчика `zswap` с объяснением принципа работы
