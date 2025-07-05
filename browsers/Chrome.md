Chrome
======

Здесь также описываются настройки для Chromium, Ungoogled Chromium.


## Полезные флаги командной строки

Следующие флаги дают минимальное потребление памяти:

```
--enable-features=MemorySaver,VaapiVideoDecoder,UseOzonePlatform
--ozone-platform=wayland
--enable-gpu-rasterization
--renderer-process-limit=2
--enable-low-end-device-mode
--remote-debugging-port=9222
```

Флаг `--remote-debugging-port=9222` позволяет управлять Chrome удаленно через порт `9222`.

При запуске Chrome может взять все эти флаги из файла конфигурации, если он есть в папке настроек. Для установленного через Flatpak Ungoogled Chromium эта папка насртоек находится здесь: `~/.var/app/io.github.ungoogled_software.ungoogled_chromium/config`
