В этой статье описывается, как настроить пробос видеокарты в виртуальную машину.


1. Сначала необходимо включить в ядре поддержку IOMMU. Нужные опции ядра зависят от производителя процессора:

        sudo nano /etc/default/grub
        # затем добавьте опцию "intel_iommu=on" в параметр GRUB_CMDLINE_LINUX_DEFAULT: 
        # GRUB_CMDLINE_LINUX_DEFAULT="quiet intel_iommu=on"

Create virtual machine with ICH9 chipset!
Install the Oracle advanced pack
VBoxManage modifyvm "Windows XP SP3 for Games" --pciattach 01:00.0


Установка qemu-kvm (http://www.howtogeek.com/117635/how-to-install-kvm-and-create-virtual-machines-on-ubuntu/)
sudo apt-get install qemu-kvm libvirt-bin bridge-utils virt-manager
потом пакеты system
потом перелогиниться, иначе прав не хватает
потом создать вирутальную машину

enabling vfio (Virtual Finction I/O)
sudo nano /etc/modules, adding following:

vfio
vfio_iommu_type1
vfio_pci

затем Grub:
sudo nano /etc/default/grub
GRUB_CMDLINE_LINUX_DEFAULT="quiet intel_iommu=on vfio_iommu_type1.allow_unsafe_interrupts=1 pci-stub.ids=10de:0fd2 pcie_acs_override=downstream kvm.ignore_msrs=1"
sudo update-grub

пишем скрипт для запуска машины: [vm.sh](vrtualization/scripts/vm.sh)


Ссылки:
- https://bbs.archlinux.org/viewtopic.php?id=162768&p=1
- https://pve.proxmox.com/wiki/Pci_passthrough
- http://habrahabr.ru/post/211909/
- http://www.pugetsystems.com/labs/articles/Multiheaded-NVIDIA-Gaming-using-Ubuntu-14-04-KVM-585/#Step1EdittheUbuntumodulesandbootloader
- http://vfio.blogspot.nl/2014/08/iommu-groups-inside-and-out.html
- http://ubuntovod.ru/instructions/probros-videokarty-v-kvm-iz-pod-ubuntu.html
