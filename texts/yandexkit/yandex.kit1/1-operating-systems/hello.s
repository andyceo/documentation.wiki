section .text
  global start ; must be declared for linker ld

start:         ; tell linker entry point
  mov edx,len
  mov ecx,msg
  mov ebx,1    ; file descriptor (stdout)
  mov eax,4    ; system call number (sys_write)
  int 0x80     ; call kernel

  mov eax,1    ; system call number (sys_exit)
  int 0x80     ; call kernel

section .data

msg db 'Hello, world!', 0xa
len equ $ - msg

; `nasm -f elf hello.s` - create object file, hello.o, in i386 format
; `ld -m elf_i386 -e start -s -o hello hello.o` - produce the 32-bit executable file
