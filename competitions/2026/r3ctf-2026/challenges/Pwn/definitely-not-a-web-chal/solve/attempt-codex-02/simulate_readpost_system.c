#include <stdlib.h>
#include <string.h>
#include <stdio.h>

int main(void) {
    char buf[0x4000];
    memset(buf, 'A', sizeof(buf));
    const char *cmd = "echo CODEX_READPOST_SYSTEM_EXECUTED";
    memcpy(buf, cmd, strlen(cmd));
    buf[strlen(cmd)] = '\0';
    int rc = system(buf);
    printf("system_rc=%d\n", rc);
    return rc;
}
