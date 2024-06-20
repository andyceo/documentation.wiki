Flatpak
=======

## Установка в Debian

    sudo apt install flatpak
    flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo

После чего выдается предупреждение о том, что следующие папки не находятся в `$XDG_DATA_DIRS`:

- `/var/lib/flatpak/exports/share`
- `/home/andyceo/.local/share/flatpak/exports/share`

После перезагрузки эти папки будут добавлены в эту переменную.

Данные приложений будут храниться в `$HOME/.var`.

Вывести список всех репозиториев:

    flatpak remotes

Установить Telegram:

    flatpak install flathub org.telegram.desktop

Посмотреть, где исполняемый файл Telegram:

    flatpak info --show-location org.telegram.desktop

Установить VSCodium:

    flatpak install flathub com.vscodium.codium
