- http://www.opennet.ru/tips/2961_linux_mdadm_raid1_disk_hotspare.shtml
- https://wiki.archlinux.org/index.php/Software_RAID_and_LVM_%28%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9%29
- https://geektimes.ru/post/78311/
- [SCT Error Recovery Control](https://habr.com/post/92701/)

I found this somewhat helpful. One step to take after making a RAID device that has more than 2TB: create a GUID partition table (GPT) for it. I used “gdisk” to accomplish this. Also didn’t need to specify parameters for XFS: past a certain size, it defines its own limits.

http://www.rodsbooks.com/gdisk/
