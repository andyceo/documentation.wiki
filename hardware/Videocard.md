  * Узнать название видеокарты в Ubuntu через консоль:

        lspci

  * Узнать в Ubuntu какой видео драйвер использует система:

        lspci -ks `lspci|grep VGA|awk '{print $1}'`

    а также

        grep Matched /var/log/Xorg.0.log

  * Ubuntu ppa для видеокарт Intel: https://launchpad.net/~glasen/+archive/intel-driver 

        sudo add-apt-repository ppa:glasen/intel-driver
        sudo aptitude update
        sudo aptitude install libdrm xserver-xorg-video-intel # это если эти драйвера еще не были установлены.
        
  * Как вручную добавить видеорежим для монитора? (Источник: [How to set a custom resolution?](http://askubuntu.com/questions/377937/how-to-set-a-custom-resolution))

        cvt 1680 1050 60

        # 1680x1050 59.95 Hz (CVT 1.76MA) hsync: 65.29 kHz; pclk: 146.25 MHz
        Modeline "1680x1050_60.00"  146.25  1680 1784 1960 2240  1050 1053 1059 1089 -hsync +vsync

        sudo xrandr --newmode "1680x1050_60.00"  146.25  1680 1784 1960 2240  1050 1053 1059 1089 -hsync +vsync

        sudo xrandr --addmode VGA-0 "1680x1050_60.00"
