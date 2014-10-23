===== Как отформатировать большой диск в файловой системе FAT32? =====

  - [[http://www.compuapps.com/download/swissknife/swissknife.htm|SwissKnife]]
  - [[http://www.ridgecrop.demon.co.uk/index.htm?fat32format.htm]]
  - [[http://tokiwa.qee.jp/EN/Fat32Formatter/index.html]]
  - [[http://www.bible-mda.ru/soft/ext2-in-windows/ext2.in.windows.html]]
  - [[http://www.bible-mda.ru/soft/debian-ntfs/debian-5.0-ntfs.html#p1]]


===== Как отключить автозагрузку? =====

  - открываем диалог "Выполнить" (Windows + r)
  - пишем gpedit.msc
  - в появившемся окне выбрать:
    Конфигурация компьютера -> Административные шаблоны -> Система -> Отключить автозапуск
  - Параметр включить.

===== Как при загрузке Windows в окне ввода пароля сделать англ. язык по умолчанию? =====

**Реестр:**
<code>
HKEY_USERS\.DEFAULT\Keyboard Layout\Preload
1 - 00000419 - русский
2 - 00000409 - английский
</code>

**Сделать:**
<code>
1 - 00000409 - английский 
2 - 00000419 - русский 
</code>

**Если сделать**
<code>
1 - 00000409
2 - 00000409
</code>

**То диалог выбора языка ввода пароля не будет доступен.**

Эти значения должны быть типа REG_SZ


===== Notepad2 вместо стандартного виндового =====

  - Как сделать Notepad2 для просмотра исходных кодов в IE?
    - найти следующий ключ в реестре (если его нет, создать): 
      <code>'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Internet Explorer\View Source Editor\Editor Name'</code>
    - Установите значение по умолчанию равным полному пути до Notepad2.exe.
  - Как сделать Notepad2 вместо стандартного виндового notepad?
      Во-первых, см. папку: `E:\Distr\Text Editors\Notepad2\Как заменить блокнот notepad2 Windows\` на моем диске с Distr.
  - Делаем автовставку времени (Shift+F5)
    Press Shift+F5 to execute a regular expression replacement macro defined in the Notepad2 ini-file. The example below updates CVS-like timestamps:
<code>
[Settings2]
...
TimeStamp=\$Date:[^\$]+\$ | $Date: %Y/%m/%d %H:%M:%S $
</code>


===== Перезагрузить винду, в том числе из RDP =====

<code>shutdown -t 0 -r -f</code>

===== Уменьшить занимаемый объем WinXP =====
http://docs.com.ru/winxp_1.php