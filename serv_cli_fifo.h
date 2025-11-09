#ifndef SERV_CLI_FIFO_H
#define SERV_CLI_FIFO_H

#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <signal.h>
#include <string.h>
#include <time.h>

#define NMAX 100
#define FIFO1 "/tmp/fifo1"
#define FIFO2 "/tmp/fifo2"

// Structure pour une question du client
typedef struct {
    pid_t client_pid;
    int n;
} Question;

// Structure pour une réponse du serveur
typedef struct {
    int numbers[NMAX];
    int count;
} Reponse;
void sigint_handler(int sig) {
    printf("\n=== Handler SIGINT appelé ===\n");
    printf("Signal %d (SIGINT) reçu mais ignoré!\n", sig);
    printf("Pour quitter, utilisez 'kill -TERM %d'\n", getpid());
    printf("Vous pouvez réessayer Ctrl+C, ça ne fonctionnera pas ;)\n");
    printf("=== Fin du handler ===\n\n");
}

#endif