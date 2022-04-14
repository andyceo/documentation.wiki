**Как отключить шифрование домашней папки, если вы нечаянно включили его при установке**

1. Создайте резервную копию вашей домашней директории

        sudo cp -rp /home/user /home/user.backup
    
    1. Тщательно проверьте комплектность резервных копий!!!
    2. Воспользуйтесь сетевым сервером резервного копирования!!!
    
2. Выйдите из менеджера рабочего стола и переключитесь в консоль (CTRL-ALT-F1) от лица root

3. Размонтируйте директорию `/home/user`

4. Удалите домашнюю директорию

        rm -rf /home/user
        
5. Удалите пакеты (перед этим, возможно, придется сделать пункт 9, иначе отказывались удалятся пакеты)

        apt-get remove ecryptfs-utils libecryptfs0
        
6. Перенесите или скопируйте домашнюю директорию из резервной копии

        mv /home/user.backup /home/user
        
7. Проверьте права и владельца новой директории

        chown user:user /home/user
        chmod 750 /home/user
        
8. Перезагрузитесь

9. Удалите файлы .Private .ecryptfs в домашней директории

        rm -rf ~/.Private
        rm -rf ~/.ecryptfs
        
10. Наслаждайтесь

Источник: http://unixforum.org/index.php?showtopic=130145



@todo вписать в туториал:

ecryptfs-recover-private /media/<UUID>/home/.ecryptfs/<USERNAME>/.Private

https://askubuntu.com/questions/238047/how-do-i-mount-an-encrypted-home-directory-on-another-ubuntu-machine
