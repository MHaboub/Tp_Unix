// #include "serv_cli_fifo.h"
// #include "Handlers_Cli.h"

// int main() {
//     /* Déclarations */
//     int fd_fifo1, fd_fifo2;
//     Question question;
//     Reponse reponse;
    
//     /* Ouverture des tubes nommés */
//     fd_fifo1 = open(FIFO1, O_WRONLY);
//     fd_fifo2 = open(FIFO2, O_RDONLY);
    
//     /* Installation des Handlers */
//     signal(SIGUSR1, hand_reveil);
//         /* Initialisation du générateur de nombres aléatoires */
//     srand(getpid());
//     /* Construction et envoi d'une question */
//     question.client_pid = getpid();
//     question.n = rand() % NMAX + 1;
    
//     printf("Client %d: Envoi question (n=%d)\n", getpid(), question.n);
//     write(fd_fifo1, &question, sizeof(Question));
    
//     /* Attente de la réponse */
//     printf("Client %d: En attente de la réponse...\n", getpid());
//     while (!reveil_recu) {
//         sleep(1);
//     }
    
//     /* Lecture de la réponse */
//     read(fd_fifo2, &reponse, sizeof(Reponse));
    
//     /* Envoi du signal SIGUSR1 au serveur */
//     // Cette étape est optionnelle selon l'énoncé
    
//     /* Traitement local de la réponse */
//     printf("Client %d: Réponse reçue (%d nombres): ", getpid(), reponse.count);
//     for (int i = 0; i < reponse.count; i++) {
//         printf("%d ", reponse.numbers[i]);
//     }
//     printf("\n");
    
//     close(fd_fifo1);
//     close(fd_fifo2);
//     printf("Client %d: Terminaison.\n", getpid());
    
//     return 0;
// }
#include "serv_cli_fifo.h"
#include "Handlers_Cli.h"

int main() {
    /* Déclarations */
    int fd_fifo1, fd_fifo2;
    Question question;
    Reponse reponse;
    signal(SIGINT, sigint_handler);  // Ignorer SIGINT dans le client
    
    /* Ouverture des tubes nommés */
    fd_fifo1 = open(FIFO1, O_WRONLY);
    if (fd_fifo1 == -1) {
        perror("Client: Erreur ouverture FIFO1");
        exit(1);
    }
    
    fd_fifo2 = open(FIFO2, O_RDONLY);
    if (fd_fifo2 == -1) {
        perror("Client: Erreur ouverture FIFO2");
        close(fd_fifo1);
        exit(2);
    }
    
    /* Installation des Handlers */
    signal(SIGUSR1, hand_reveil);
    
    /* Initialisation du générateur de nombres aléatoires */
    srand(getpid());
    
    /* Construction et envoi d'une question */
    question.client_pid = getpid();
    question.n = rand() % NMAX + 1;
    
    printf("Client %d: Envoi question (n=%d)\n", getpid(), question.n);
    write(fd_fifo1, &question, sizeof(Question));
    
    /* Attente de la réponse */
    printf("Client %d: En attente de la réponse...\n", getpid());
    
    // Attente active avec timeout
    
    while (!reveil_recu ) {
        sleep(1);
        
    }
    
    if (!reveil_recu) {
        printf("Client %d: Timeout - aucune réponse reçue\n", getpid());
        close(fd_fifo1);
        close(fd_fifo2);
        exit(3);
    }
    
    /* Lecture de la réponse */
    int bytes_read = read(fd_fifo2, &reponse, sizeof(Reponse));
    if (bytes_read != sizeof(Reponse)) {
        printf("Client %d: Erreur lecture réponse\n", getpid());
        close(fd_fifo1);
        close(fd_fifo2);
        exit(4);
    }
    // sleep(5); 
    // sleep(5); 
    // sleep(5); // Assurer que le signal est bien traité avant de continuer
    /* Traitement local de la réponse */
    printf("Client %d: Réponse reçue (%d nombres): ", getpid(), reponse.count);
    for (int i = 0; i < reponse.count; i++) {
        printf("%d ", reponse.numbers[i]);
    }
    printf("\n");
    
    close(fd_fifo1);
    close(fd_fifo2);
    
    return 0;
}
