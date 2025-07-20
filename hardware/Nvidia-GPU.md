Nvidia
======

## Установка проприетарных драйверов Nvidia

Основной источник: https://docs.nvidia.com/datacenter/tesla/driver-installation-guide/index.html#debian-installation

Инструкция и пояснения от Debian: https://wiki.debian.org/NvidiaGraphicsDrivers

Установить `gcc`: `sudo apt isntall gcc`

Загрузить ключ в `/etc/apt/keyrings/` (ключ не должен хранится в `/etc/apt/trusted.gpg.d`, потому что ключи оттуда используются для любых репозиториев, у которых не указан `signed-by`):

    curl -fsSL https://developer.download.nvidia.com/compute/cuda/repos/debian12/x86_64/3bf863cc.pub | sudo gpg --dearmor -o /etc/apt/keyrings/nvidia.gpg

Прописать репозиторий:

    echo "deb [signed-by=/etc/apt/keyrings/nvidia.gpg] https://developer.download.nvidia.com/compute/cuda/repos/debian12/x86_64/ /" | sudo tee /etc/apt/sources.list.d/nvidia.list

Обновить список пакетов:

    sudo apt update

Если ядро было установлено из бекпортов, то поставить и заголовки для него: `sudo apt install linux-headers-$(uname -r)`

Установить драйвера:

    sudo apt -V install cuda-drivers  # закрытая архитектура, подойдет как правило для большинства
    # sudo apt -V install nvidia-open  # открытая архитектура, для новейшего оборудования (от Turing включительно)

Перезагрузить: `sudo reboot`

Выполнить действия после установки и перезагрузки:

    sudo systemctl restart nvidia-persistenced.service

Проверить, что все установилось и работает:

    cat /proc/driver/nvidia/version
    nvidia-smi


## Мониторинг карт Nvidia

Штатная утилита: `nvidia-smi`

Также доступна утилита `nvtop`:

    sudo apt install nvtop

Запустить ее:

    nvtop

Также есть `nvitop` (интегрируется с Grafana): https://github.com/XuehaiPan/nvitop

Также можно мониторить в Jupyter Notebook: https://developer.nvidia.com/blog/gpu-dashboards-in-jupyter-lab/


## Диагностика

    nvidia-smi

    lspci | grep -i nvidia

    lspci | grep -i vga

    sudo dmesg | grep NVRM
