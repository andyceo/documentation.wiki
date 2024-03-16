Gnome
=====

Данная страница посвящена настройке десктоп-окружения [Gnome](https://www.gnome.org/).


## Первоначальная настройка Gnome 43

- настроить правый клик для тачпада для ноутбука Dell XPS 13, действует мгновенно:

        gsettings set org.gnome.desktop.peripherals.touchpad click-method areas

- отключить Suspend
- сделать русский язык по умолчанию (в конечном итоге в Debian помогло только: `export LANGUAGE=ru_RU.UTF-8` в `~/.profile`)
- настроить переключатель языков на Alt+Shift
- показывать иконки приложений в системной панели:

        sudo apt install gnome-shell-extension-appindicator  # restart Gnome session needed
        gnome-extensions enable ubuntu-appindicators@ubuntu.com  # for Debian


## Расширения Gnome

- `gnome-extensions list`: список установленных расширений Gnome
- `gnome-extensions list --enabled`: список включенных расширений
- `gsettings get org.gnome.shell enabled-extensions`: тоже список включенных расширений


## Nautilus (файловый менеджер)

Чтобы в свойствах файла показать вкладку, на которой можно вычислить хэш файла, в Debian/Ubuntu нужно поставить пакет:

    sudo apt install nautilus-gtkhash

После установки, нужно будет перезагрузить Наутилус (закрыть все его окна может быть недостаточно).
