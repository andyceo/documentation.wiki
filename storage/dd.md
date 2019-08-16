
dd if=/dev/sda of=/dev/sdb bs=64k


https://dimitar.me/clone-disk-drives-with-ubuntu/
https://unix.stackexchange.com/questions/161859/can-dd-be-used-to-clone-to-a-smaller-hdd-knowing-that-partitions-will-need-ed


dd if=/dev/sdb of=/dev/sda bs=4M conv=notrunc,noerror,sync status=progress
