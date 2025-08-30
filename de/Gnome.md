Gnome
=====

Данная страница посвящена настройке десктоп-окружения [Gnome](https://www.gnome.org/).


## Первоначальная настройка Gnome 43

- настроить правый клик для тачпада для ноутбука Dell XPS 13, действует мгновенно:

      gsettings set org.gnome.desktop.peripherals.touchpad click-method areas

- отключить Suspend (в стандартных настройках гнома)
- сделать русский язык по умолчанию (в конечном итоге в Debian помогло только: `export LANGUAGE=ru_RU.UTF-8` в `~/.profile`)
- настроить переключатель языков на Alt+Shift (нельзя сделать из настроек, Alt+Shift почему-то блокируется), действует мгновенно:

      # сначала посмотрим текущие настройки переключения раскладок
      gsettings get org.gnome.desktop.wm.keybindings switch-input-source
      gsettings get org.gnome.desktop.wm.keybindings switch-input-source-backward

      # теперь поменяем настройки и проверим что все сработало
      gsettings set org.gnome.desktop.wm.keybindings switch-input-source "['<Alt>Shift_L']"
      gsettings get org.gnome.desktop.wm.keybindings switch-input-source

- показывать иконки приложений в системной панели:

      sudo apt install gnome-shell-extension-appindicator  # restart Gnome session needed
      gnome-extensions enable ubuntu-appindicators@ubuntu.com  # for Debian


## Расширения Gnome

- `gnome-extensions list`: список установленных расширений Gnome
- `gnome-extensions list --enabled`: список включенных расширений
- `gsettings get org.gnome.shell enabled-extensions`: тоже список включенных расширений

Также можно установить пакет [`gnome-extensions-cli`](https://github.com/essembeh/gnome-extensions-cli) (лучше всего с помощью `pipx`): `pipx install gnome-extensions-cli`. С помощью этого расширения можно искать и устанавливать расширения Gnome:

    gext list
    gext list --all
    gext search ddterm
    gext install ...


## Nautilus (файловый менеджер)

Чтобы в свойствах файла показать вкладку, на которой можно вычислить хэш файла, в Debian/Ubuntu нужно поставить пакет:

    sudo apt install nautilus-gtkhash

После установки, нужно будет перезагрузить Наутилус (закрыть все его окна может быть недостаточно).


## Удаленный рабочий стол (Remote Desktop)

Доступен из настроек Gnome: "Общий доступ"

Есть некоторые танцы с бубном. Возможно, придется рестартовать некоторые сервисы.


## Устранение неполадков (troubleshooting)

Иногда интерфейс Gnome подвисает, особенно при переключении окон по Alt+Tab. В таком случае можно:

- Нажать Alt + F1 или Alt + F2 и перелогиниться в пользовательскую сессию (все окна сохранятся)
- Нажать Alt + F2, нажать `r`, потом `Enter` - это если способ выше не помог

см. https://askubuntu.com/questions/455301/how-can-i-restart-gnome-shell-after-it-freezes-or-becomes-unresponsive
