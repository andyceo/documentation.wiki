Firefox
=======

## Тонкая настройка (about:config)

После изменения настроек, возможно, придется перезагрузить Firefox.

- `gfx.webrender.all` -> `true`: аппаратное ускорение видео
- `media.ffmpeg.vaapi.enabled`: -> `true`: аппаратное ускорение видео
- `network.dns.offline-local`: -> `false`: после этого читает `/etc/hosts/`

Описание некоторых настроек: http://kb.mozillazine.org/About:config_entries


## Разное

Посмотреть количество открытых вкладок (табов):

Открыть `about:telemetry`, нажать `Скаляры` в боковом меню (или открыть [ссылку](about:telemetry#scalars-tab_search=tab): `about:telemetry#scalars-tab_search=tab`)

Ключ `browser.engagement.max_concurrent_tab_count` покажет число активных вкладок в сессии. Значение не обновляется при закрытии вкладки. Для обновления придется перезапустить браузер.

Ключ `browser.engagement.tab_open_event_count` показывает количество открытых вкладок на текущий момент и обновляется динамически.
