#include "serv_cli_fifo.h"
#include "Handlers_Serv.h"
#include <errno.h>


int main() {
    /* Déclarations */
    int fd_fifo1, fd_fifo2;
    Question question;
    Reponse reponse;
    
    /* Création des tubes nommés */
    unlink(FIFO1); // Nettoyer avant de créer
    unlink(FIFO2);
    
    if (mkfifo(FIFO1, 0666) == -1) {
        perror("Erreur création FIFO1");
        exit(1);
    }
    
    if (mkfifo(FIFO2, 0666) == -1) {
        perror("Erreur création FIFO2");
        unlink(FIFO1);
        exit(2);
    }
    printf("Serveur démarré 1 (PID: %d)\n", getpid());
    /* Initialisation du générateur de nombres aléatoires */
    srand(getpid());
    
    /* Installation des Handlers */
    signal(SIGUSR1, hand_reveil);
    signal(SIGKILL, fin_serveur);
    signal(SIGINT, sigint_handler);
        struct sigaction sa;
    
    // Initialiser la structure sigaction
    sa.sa_handler = SIG_IGN;
    sigemptyset(&sa.sa_mask);
    sa.sa_flags = 0;
    
    // Ignorer tous les signaux sauf SIGKILL (9) et SIGSTOP (19)
    for (int i = 1; i < NSIG; i++) {
        if (i != SIGKILL && i != SIGUSR1 && i != SIGINT) {
            sigaction(i, &sa, NULL);
        }
    }
    
    printf("Serveur démarré (PID: %d)\n", getpid());
    
    
    while(1) {
        /* Ouverture des tubes nommés - LES REOUVRIR À CHAQUE CYCLE */
        printf("Serveur: Ouverture FIFO1 en lecture...\n");
        fd_fifo1 = open(FIFO1, O_RDONLY);
        if (fd_fifo1 == -1) {
            perror("Erreur ouverture FIFO1 en lecture");
            continue;
        }
        
        printf("Serveur: Ouverture FIFO2 en écriture...\n");
        fd_fifo2 = open(FIFO2, O_WRONLY);
        if (fd_fifo2 == -1) {
            perror("Erreur ouverture FIFO2 en écriture");
            close(fd_fifo1);
            continue;
        }
        
        /* lecture d'une question */
        printf("Serveur: En attente d'une question...\n");
        int bytes_read = read(fd_fifo1, &question, sizeof(Question));
        
        if (bytes_read == sizeof(Question)) {
            printf("Serveur: Question reçue du client %d (n=%d)\n", 
                   question.client_pid, question.n);
            
            
            /* construction de la réponse */
            reponse.count = question.n;
            
            for (int i = 0; i < question.n; i++) {
                reponse.numbers[i] = rand() % 10 + 1;
            }
     
            
            
            /* envoi de la réponse */
            printf("Serveur: Écriture dans FIFO2...\n");
            int bytes_written = write(fd_fifo2, &reponse, sizeof(Reponse));
            
            
            
            if (bytes_written != sizeof(Reponse)) {
                perror("Erreur écriture FIFO2");
            } else {
                /* envoi du signal SIGUSR1 au client concerné */
                printf("Serveur: Envoi SIGUSR1 au client %d\n", question.client_pid);
                kill(question.client_pid, SIGUSR1);
                
                printf("Serveur: Réponse envoyée au client %d\n", question.client_pid);
                
            }
        } else if (bytes_read == -1) {
            perror("Erreur lecture FIFO1");
        }
        
        /* Fermer les FIFOs pour le prochain cycle */
        close(fd_fifo1);
        close(fd_fifo2);
        printf("Serveur: FIFOs fermés, attente prochain client...\n\n");
    }
    
    return 0;
}