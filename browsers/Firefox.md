Firefox
=======

## Установка Firefox в Debian

По умолчанию в Debian используется ESR-версия Firefox (с длительной поддержкой, обновляется раз в несколько месяцев) и она уже установлена (для десктопов).

- https://wiki.debian.org/Firefox
- https://support.mozilla.org/en-US/kb/install-firefox-linux


## Аппаратное ускорение в Firefox при использовании видеокарт Nvidia

...требует установки `nvidia-vaapi-driver`: `apt install nvidia-vaapi-driver`

Или скомпилировать и установить из исходников: https://github.com/elFarto/nvidia-vaapi-driver


## Тонкая настройка (about:config)

После изменения настроек, возможно, придется перезагрузить Firefox.

- `gfx.webrender.all` -> `true`: аппаратное ускорение видео
- `media.ffmpeg.vaapi.enabled`: -> `true`: аппаратное ускорение видео
- `network.dns.offline-local`: -> `false`: после этого читает `/etc/hosts/`

- `dom.webgpu.enabled` -> `true`
- `layers.gpu-process.enabled` `false` -> `true`
- `layers.mlgpu.enabled` add, set to `true`
- `media.gpu-process-decoder` `false` -> `true`

Описание некоторых настроек: http://kb.mozillazine.org/About:config_entries

Потом нужно перезагрузить Firefox и посмотреть, что получилось, на странице `about:support`

См. также https://askubuntu.com/questions/1477892/firefox-refuse-to-use-gpu-hardware-acceleration-with-nvidia-gpu-how-to-fix


### Тонкая настройка кешей

- `browser.cache.disk.enable` to enable/disable disk cache
- `browser.cache.disk.smart_size.first_run` to control whether the maximum disk cache size is automatically set (I disabled this just to be safe, may no longer be relevant?)
- `browser.cache.disk.capacity`
- `browser.cache.memory.enable` to enable/disable memory cache
- `browser.cache.memory.capacity` to set the maximum memory cache size


### Разные настройки

-  `layout.css.devPixelsPerPx` -> 1.5 That corresponds to 150% of the classic font size (default is -1)


## Разное

Посмотреть количество открытых вкладок (табов):

Открыть `about:telemetry`, нажать `Скаляры` в боковом меню (или открыть [ссылку](about:telemetry#scalars-tab_search=tab): `about:telemetry#scalars-tab_search=tab`)

Ключ `browser.engagement.max_concurrent_tab_count` покажет число активных вкладок в сессии. Значение не обновляется при закрытии вкладки. Для обновления придется перезапустить браузер.

Ключ `browser.engagement.tab_open_event_count` показывает количество открытых вкладок на текущий момент и обновляется динамически.

Также интересное про тонкую настройку Firefox:

- https://soft-tuning.ru/programmy/7-firefox-настройка-через-config.html
- https://habr.com/ru/post/136743/
