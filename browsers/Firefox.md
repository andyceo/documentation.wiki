Firefox
=======

## Тонкая настройка (about:config)

После изменения настроек, возможно, придется перезагрузить Firefox.

- `gfx.webrender.all` -> `true`: аппаратное ускорение видео
- `media.ffmpeg.vaapi.enabled`: -> `true`: аппаратное ускорение видео
- `network.dns.offline-local`: -> `false`: после этого читает `/etc/hosts/`

Описание некоторых настроек: http://kb.mozillazine.org/About:config_entries
