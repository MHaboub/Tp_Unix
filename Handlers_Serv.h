#ifndef HANDLERS_SERV_H
#define HANDLERS_SERV_H

#include "serv_cli_fifo.h"

void hand_reveil(int sig) {
    printf("Serveur: Réveil après réception de SIGUSR1\n");
}

void fin_serveur(int sig) {
    printf("Serveur: Fin du serveur (signal %d)\n", sig);
    // Nettoyage
    unlink(FIFO1);
    unlink(FIFO2);
    exit(0);
}

#endif