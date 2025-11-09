#!/bin/bash
echo "=== Test du système de communication par tubes nommés ==="

# Nettoyage initial
make clean

echo "Compilation..."
make

echo "Démarrage du serveur..."
./serveur &
SERVEUR_PID=$!
echo "Serveur PID: $SERVEUR_PID"

# Attendre plus longtemps pour le démarrage du serveur
sleep 3

echo "Lancement des clients séquentiellement..."
for i in {1..3}; do
    echo "=== Client $i ==="
    ./client
    echo "Client $i terminé"
    sleep 1
done

echo "Arrêt du serveur..."
kill $SERVEUR_PID
sleep 1

# Nettoyage final
make clean

echo "=== Test terminé ==="