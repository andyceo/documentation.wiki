## Acer Liquid S100

Как сделать adhoc wifi ?

Adding your ad-hoc SSID in Settings->Wireless & Network, then do the following modification in data/misc/wifi/wpa_supplicant.conf:

1)Add
ap_scan=2
at the beginning.
2)Locate the "network" section corresponded to your ad-hoc network, add "mode=1" in that section.
3)If the previous two steps don't solve the problem, try adjust the priority of the ad-hoc network to the highest: make sure "priority=1" in its network section, and modify other sections' priorities sequentially.


Раньше файл wpa_supplicant.conf назывался wpa.conf

## Asus ZenFone Laser 

ASUS_Z00ED

ZE500KL

- [Asus ZenFone 2 Laser ZE550KL - Прошивка CyanogenMod](http://4pda.ru/forum/index.php?showtopic=733580)
- [Information: Asus Zenfone 2 Laser (720p) ("Z00L")](https://wiki.cyanogenmod.org/w/Z00L_Info) - информация о Asus Zenfone на сайте Cyanogenmod.org
