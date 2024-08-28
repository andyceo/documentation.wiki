zswap
=====

Подробности: https://wiki.archlinux.org/title/Zswap_(%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9)

	# cat /etc/default/grub | grep GRUB_CMDLINE_LINUX_DEFAULT
	GRUB_CMDLINE_LINUX_DEFAULT="quiet zswap.enabled=1 zswap.compressor=zstd zswap.max_pool_percent=10 zswap.zpool=zsmalloc"
