Firefox
=======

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


## Разное

Посмотреть количество открытых вкладок (табов):

Открыть `about:telemetry`, нажать `Скаляры` в боковом меню (или открыть [ссылку](about:telemetry#scalars-tab_search=tab): `about:telemetry#scalars-tab_search=tab`)

Ключ `browser.engagement.max_concurrent_tab_count` покажет число активных вкладок в сессии. Значение не обновляется при закрытии вкладки. Для обновления придется перезапустить браузер.

Ключ `browser.engagement.tab_open_event_count` показывает количество открытых вкладок на текущий момент и обновляется динамически.
