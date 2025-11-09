import tkinter as tk
import subprocess
import threading
import os
import signal

class TPInterface:
    def __init__(self, root):
        self.root = root
        self.root.title("Communication par Tubes Nommés")
        self.root.geometry("600x400")
        
        self.serveur_process = None
        self.client_processes = []
        
        # Frame principal
        main_frame = tk.Frame(root)
        main_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Boutons de contrôle
        control_frame = tk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=5)
        
        tk.Button(control_frame, text="Démarrer Serveur", 
                 command=self.demarrer_serveur, bg="green", fg="white").pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="Arrêter Serveur", 
                 command=self.arreter_serveur, bg="red", fg="white").pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="Lancer Client", 
                 command=self.lancer_client, bg="blue", fg="white").pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="Nettoyer Tubes", 
                 command=self.nettoyer_tubes, bg="orange").pack(side=tk.LEFT, padx=5)
        
        # Zone de texte pour les logs
        self.text_log = tk.Text(main_frame, height=20, width=70)
        self.text_log.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(self.text_log)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.text_log.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.text_log.yview)
        
        self.log("Interface initialisée. Prête à utiliser.")
    
    def log(self, message):
        self.text_log.insert(tk.END, f"{message}\n")
        self.text_log.see(tk.END)
        self.root.update()
    
    def demarrer_serveur(self):
        def run_serveur():
            self.log("Démarrage du serveur...")
            self.serveur_process = subprocess.Popen(["./serveur"], 
                                                   stdout=subprocess.PIPE, 
                                                   stderr=subprocess.STDOUT,
                                                   text=True)
            
            # Lire la sortie en temps réel
            for line in self.serveur_process.stdout:
                self.log(f"SERVEUR: {line.strip()}")
        
        threading.Thread(target=run_serveur, daemon=True).start()
    
    def arreter_serveur(self):
        if self.serveur_process:
            self.log("Arrêt du serveur...")
            os.kill(self.serveur_process.pid, signal.SIGTERM)
            self.serveur_process = None
    
    def lancer_client(self):
        def run_client():
            self.log("Lancement d'un client...")
            process = subprocess.Popen(["./client"], 
                                     stdout=subprocess.PIPE, 
                                     stderr=subprocess.STDOUT,
                                     text=True)
            self.client_processes.append(process)
            
            # Lire la sortie en temps réel
            for line in process.stdout:
                self.log(f"CLIENT: {line.strip()}")
        
        threading.Thread(target=run_client, daemon=True).start()
    
    def nettoyer_tubes(self):
        self.log("Nettoyage des tubes nommés...")
        try:
            os.system("rm -f /tmp/fifo1 /tmp/fifo2")
            self.log("Tubes nettoyés")
        except Exception as e:
            self.log(f"Erreur nettoyage: {e}")

if __name__ == "__main__":
    # Compilation des programmes C
    print("Compilation des programmes...")
    os.system("gcc -o serveur serveur.c")
    os.system("gcc -o client client.c")
    
    # Lancement de l'interface
    root = tk.Tk()
    app = TPInterface(root)
    root.mainloop()