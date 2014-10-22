====== Устанавливаем Kerio VPN на Ubuntu 12.04.1 с архитектурой amd64 ======

  - Скачать Kerio VPN Client http://www.kerio.com/download.php?server=us&product=kerio-control-vpnclient-linux.deb&lang=us в папку /tmp
  - Создать в /tmp файл videbcontrol с содержимым:<file videbcontrol>
#!/bin/bash

if [[ -z "$1" ]]; then
  echo "Syntax: $0 debfile"
  exit 1
fi

DEBFILE="$1"
TMPDIR=`mktemp -d /tmp/deb.XXXXXXXXXX` || exit 1
OUTPUT=`basename "$DEBFILE" .deb`.modfied.deb

if [[ -e "$OUTPUT" ]]; then
  echo "$OUTPUT exists."
  rm -r "$TMPDIR"
  exit 1
fi

dpkg-deb -x "$DEBFILE" "$TMPDIR"
dpkg-deb --control "$DEBFILE" "$TMPDIR"/DEBIAN

if [[ ! -e "$TMPDIR"/DEBIAN/control ]]; then
  echo DEBIAN/control not found.

  rm -r "$TMPDIR"
  exit 1
fi

CONTROL="$TMPDIR"/DEBIAN/control

MOD=`stat -c "%y" "$CONTROL"`
vi "$CONTROL"

if [[ "$MOD" == `stat -c "%y" "$CONTROL"` ]]; then
  echo Not modfied.
else
  echo Building new deb...
  dpkg -b "$TMPDIR" "$OUTPUT"
fi

rm -r "$TMPDIR"
</file> Можно изменить редактор с vi на nano или mcedit: vi "$CONTROL" -> nano "$CONTROL"
  - Прописать этому файлу videbcontrol права на выполнение:<code bash>andyceo@computer:/tmp$ chmod +x videbcontrol</code>
  - Запустить ./videbcontrol kerio-control-vpnclient-7.3.2-4445-linux.deb (or replace with the name for whatever version you downloaded). В редакторе, заменить строку "Architecture: i386" на "Architecture: amd64".
  - Должен появится файл kerio-control-vpnclient-7.3.2-4445-linux.modified.deb в папке /tmp. Установим его:<code bash>andyceo@computer:/tmp$ sudo dpkg -i kerio-control-vpnclient-7.3.2-4445-linux.modfied.deb</code> При установке, он попросит его сконфигурировать. После установки, он сразу подключится и поднимет VPN.
  - GUI-клиента для этого VPN нет, так что читайте README по адресу: /usr/share/doc/kerio-control-vpnclient/README и выясните, как управлять клиентом.

Ссылки:
  - http://www.kerio.com/control/download
  - http://ubuntuforums.org/showthread.php?t=1924727
  - http://ubuntuforums.org/showthread.php?t=636724