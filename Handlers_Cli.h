#ifndef HANDLERS_CLI_H
#define HANDLERS_CLI_H

#include "serv_cli_fifo.h"

int reveil_recu = 0;

void hand_reveil(int sig) {
    printf("Client: Réponse prête (signal SIGUSR1 reçu)\n");
    reveil_recu = 1;
}

#endif