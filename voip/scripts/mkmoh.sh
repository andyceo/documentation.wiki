#!/usr/bin/env bash

# @see /etc/asterisk/musiconhold.conf

DIR="/var/lib/asterisk/moh"
ASTERISK_USER="asterisk"
ASTERISK_GROUP="asterisk"

apt-get install libsox-fmt-mp3

for f in ./*.mp3
do
  filename=$(basename "$f")
  echo "$filename..."
  TARGET="/$DIR/$filename.wav"
  #avconv -i $1 -map 0 -map_metadata 0:s:0 -ac 1 -ar 8000 $TARGET
  sox "$f" -c1 -r 8000 --norm=-3 "$TARGET"
  chown "$ASTERISK_USER:$ASTERISK_GROUP $TARGET";
  chmod 640 "$TARGET"
done
