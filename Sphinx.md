*Sphinx - поисковый движок*


## Установка Sphinx из исходников, последней версии на Ubuntu 11.04 ##


    sudo aptitude install build-essential libmysqlclient-dev
    wget http://sphinxsearch.com/files/sphinx-2.0.1-beta.tar.gz
    tar xvzf sphinx-2.0.1-beta.tar.gz
    cd sphinx-2.0.1-beta/
    ./configure --with-mysql-includes=/usr/include/mysql --with-mysql-libs=/usr/lib/mysql
    make
    sudo make install


Нужно будет создать папки для логов и индексов, обычно это должно делаться в папке `/usr/local/var` для всех установленных из исходников программ.


## Установка Sphinx из PPA ##

    sudo add-apt-repository ppa:sphinxsearch/sphinxsearch-beta
    sudo aptitude update
    sudo aptitude install sphinxsearch


После установки, нужно позволить демону поиска запуск: `START=YES`


## Установка программ для работы mlb, с базой данных Oracle под Ubuntu 11.04 ##

  - понадобятся следующие пакеты:

        sudo aptitude install alien python-dev libaio-dev

    `python-dev` является виртуальным пакетом и под Ubuntu 11.04 указывает на `python2.7-dev`
    Также потребуется утилита `cx-oracle` из `Python Packages index` (`pypi`), но чтобы ее поставить, нам необходимо произвести все следующие действия.

  - [Скачать Oracle Instant Client](http://www.oracle.com/technetwork/database/features/instant-client/index-097480.html?ssSourceSiteId=ocomen): на странице выбрать свою архитектуру, например, **Instant Client for Linux x86-64**, затем скачать следующие rpm-пакеты:
    * oracle-instantclient11.2-basic-11.2.0.2.0.x86_64.rpm (58,296,106 bytes) (cksum - 2478810042) - это **Instant Client Package - Basic** *(могут быть различия в номере версии, выбирайте последнюю)*
    * oracle-instantclient11.2-devel-11.2.0.2.0.x86_64.rpm (608,014 bytes) (cksum - 2458530753) - это **Instant Client Package - SDK** *(могут быть различия в номере версии, выбирайте последнюю)*
    
  - затем, с помощью утилиты alien конвертировать rpm-пакеты в deb-пакеты:

        sudo alien --scripts oracle-instantclient*.rpm

    (нужно быть в папке, где лежат скачанные rpm-пакеты)
    
  - установить deb-пакеты. При установке может возникнуть предупреждение, в котором будет сказано, что пакеты плохого качества, обычно это бывает из-за некорректно проставленной почты. Игнорировать предупреждение и поставить пакеты.
  
  - далее, необходимо настроить переменную окружения `ORACLE_HOME`, которая будет указывать на папку с установленными пакетами Instant Client'а. Для начала, посмотрим информацию об установленных пакетах:

        dpkg -L oracle-instantclient11.2-basic
        dpkg -L oracle-instantclient11.2-devel

    В случае 64-битной системы, нас будет интересовать папка наподобие `/usr/lib/oracle/11.2/client64`. Нужно задать переменную `ORACLE_HOME=/usr/lib/oracle/11.2/client64`, так, чтобы она была видна и из-под текущего пользователя, и из под `root`. Для этого нужно:
    
    * создать файл в `/etc/profile.d`:

            cd /etc/profile.d
            touch oraclesucks.sh
            cat oraclesucks.sh
            export ORACLE_HOME=/usr/lib/oracle/11.2/client64

    * в файле `/etc/sudoers` прописать сохранение переменной `ORACLE_HOME` при выполнении команды `sudo` директивой `env_keep`:

            sudo visudo
              Defaults env_keep = "ORACLE_HOME PATH"

  - далее, нужно прописать настройки доступа к базам данных, к которым планируется доступ через **Oracle Instant Client**:
  
    * создать папку в $ORACLE_HOME:

            mkdir -p network/admin/

    * положить туда файл `tsnames.ora`:

            network/admin/tsnames.ora

      файл следующего содержания:

            YOURNAME1 =
              (DESCRIPTION =
                (ADDRESS_LIST =
                  (ADDRESS = (PROTOCOL = TCP) (HOST = xxx.xxx.xxx.xxx) (PORT = 1521))
                )
                (CONNECT_DATA =
                  (SID = YOURNAME1)
                  (SERVICE_NAME = YOURNAME1)
                  (SERVER = DEDICATED)
                )
              )
            
            YOURNAME2 =
              (DESCRIPTION =
                (ADDRESS_LIST =
                  (ADDRESS = (PROTOCOL = TCP) (HOST = yyy.yyy.yyy.yyy) (PORT = 1521))
                )
                (CONNECT_DATA =
                  (SID = YOURNAME2)
                  (SERVICE_NAME = YOURNAME2)
                  (SERVER = DEDICATED)
                )
              )

  - поставить пакет `cx-Oracle`, для работы Python с Oracle:

        sudo pip install cx-Oracle

    Должно все успешно скомпилироваться, и можно запускать mlb.
    
  - после установки, возможно, придется вручную прописывать пути до некоторых оракловых библиотек. Для этого надо добавить файлы с описанием путей в `/etc/ld.so.conf.d/`:
  
        cd /etc/ld.so.conf.d/
        touch oraclesucks.conf
        cat oraclesucks.conf
          /usr/lib/oracle/11.2/client64/lib

Посмотреть текущий реестр динамических библиотек: `ldconfig -p`
