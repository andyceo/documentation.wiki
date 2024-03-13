## Realtek Semiconductor Co., Ltd. RTL8188CE 802.11b/g/n WiFi Adapter

	for slot in $(lspci | grep -i wifi | awk '{print $1}'); do lspci -ks "$slot"; done

	07:00.0 Network controller: Realtek Semiconductor Co., Ltd. RTL8188CE 802.11b/g/n WiFi Adapter (rev 01)
		Subsystem: Realtek Semiconductor Co., Ltd. RTL8188CE 802.11b/g/n WiFi Adapter
		Kernel driver in use: rtl8192ce
		Kernel modules: rtl8192ce

Проблемы с драйвером rtl8192ce.

Посмотреть драйверы:

    lsmod | grep rtl

Можно выгрузить/загрузить:

	sudo modprobe -r rtl8192ce  # выгрузить
	sudo modprobe rtl8192ce  # загрузить обратно

Посмотреть, с какими опциями был загружен драйвер:

    systool -v -m rtl8192ce

Также, можно попробовать конфигурацию, предложенную в файле `files/configs/modprobe.d/rtl8192ce.conf`

Также, можно попробовать скомпилировать альтернативный драйвер с Github (см. ссылки).

Ссылки:

- https://ubuntuforums.org/showthread.php?t=1981968&page=3
- https://github.com/FreedomBen/rtl8188ce-linux-driver
- https://bbs.archlinux.org/viewtopic.php?id=132931
