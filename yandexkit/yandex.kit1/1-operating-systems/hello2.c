#include <unistd.h>
/* ... */
const char msg[] = "Hello world";
write (STDOUT_FILENO, msg, sizeof(msg) - 1);

/* Где вызов функции write превращвется в syscall? */

