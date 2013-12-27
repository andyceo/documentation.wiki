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
