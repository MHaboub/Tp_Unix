import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import subprocess
import threading
import os
import signal

class TPInterface:
    def __init__(self, root):
        self.root = root
        self.root.title("Communication par Tubes Nommés")
        self.root.geometry("800x600")
        
        self.serveur_process = None
        self.client_windows = []
        self.client_counter = 0  # Compteur global pour tous les clients
        
        # Style pour les boutons
        style = ttk.Style()
        style.configure('Big.TButton', font=('Arial', 12), padding=10)
        
        # Frame principal
        main_frame = tk.Frame(root, bg='#f0f0f0')
        main_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        # Titre
        title_label = tk.Label(main_frame, text="Système Client-Serveur", 
                              font=('Arial', 16, 'bold'), bg='#f0f0f0')
        title_label.pack(pady=(0, 20))
        
        # Frame pour les boutons de contrôle
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(fill=tk.X, pady=10)
        
        # Bouton Lancer Serveur (icône serveur)
        self.btn_serveur = ttk.Button(button_frame, text="🚀 Lancer Serveur", 
                                     command=self.demarrer_serveur, style='Big.TButton')
        self.btn_serveur.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
      
        # Bouton Client Simple (icône personne)
        self.btn_client_simple = ttk.Button(button_frame, text="👤 Client Simple", 
                                           command=self.lancer_client_simple, style='Big.TButton')
        self.btn_client_simple.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # Bouton Clients Multiples (icône personnes)
        self.btn_clients_multiples = ttk.Button(button_frame, text="👥 Clients Multiples", 
                                               command=self.lancer_clients_multiples, style='Big.TButton')
        self.btn_clients_multiples.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # Frame pour les informations du serveur
        info_frame = tk.LabelFrame(main_frame, text="Informations Serveur", 
                                  font=('Arial', 12, 'bold'), bg='#f0f0f0')
        info_frame.pack(fill=tk.X, pady=10)
        
        info_content = tk.Frame(info_frame, bg='#f0f0f0')
        info_content.pack(fill=tk.X, padx=10, pady=10)
        
        # Labels d'information
        self.pid_var = tk.StringVar(value="N/A")
        self.status_var = tk.StringVar(value="Arrêté")
        
        tk.Label(info_content, text="PID:", font=('Arial', 10, 'bold'), 
                bg='#f0f0f0').grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        tk.Label(info_content, textvariable=self.pid_var, font=('Arial', 10), 
                bg='#f0f0f0', fg='blue').grid(row=0, column=1, sticky=tk.W, padx=(0, 20))
        
        tk.Label(info_content, text="Statut:", font=('Arial', 10, 'bold'), 
                bg='#f0f0f0').grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        tk.Label(info_content, textvariable=self.status_var, font=('Arial', 10), 
                bg='#f0f0f0', fg='green').grid(row=0, column=3, sticky=tk.W)
        
        # Frame pour les logs
        log_frame = tk.Frame(main_frame, bg='#f0f0f0')
        log_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Label pour les logs
        log_label = tk.Label(log_frame, text="Journal des événements:", 
                            font=('Arial', 12, 'bold'), bg='#f0f0f0')
        log_label.pack(anchor=tk.W)
        
        # Zone de texte pour les logs avec scrollbar
        self.text_log = scrolledtext.ScrolledText(log_frame, height=15, width=80,
                                                 font=('Consolas', 10))
        self.text_log.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Status bar
        self.status_bar_var = tk.StringVar()
        self.status_bar_var.set("Prêt")
        status_bar = tk.Label(main_frame, textvariable=self.status_bar_var, 
                             relief=tk.SUNKEN, anchor=tk.W, bg='#e0e0e0')
        status_bar.pack(fill=tk.X, pady=(5, 0))
        
        self.log("Interface initialisée. Prête à utiliser.")
    
    def log(self, message):
        self.text_log.insert(tk.END, f"{message}\n")
        self.text_log.see(tk.END)
        self.root.update()
    
    def demarrer_serveur(self):
        def run_serveur():
            self.log("🚀 Démarrage du serveur...")
            self.status_var.set("En cours")
            self.status_bar_var.set("Serveur en cours d'exécution")
            try:
                self.serveur_process = subprocess.Popen(["./serveur"], 
                                                       stdout=subprocess.PIPE, 
                                                       stderr=subprocess.STDOUT,
                                                       text=True,
                                                       bufsize=1,
                                                       universal_newlines=True)
                
                self.pid_var.set(str(self.serveur_process.pid))
                self.log(f"✅ Serveur démarré avec PID: {self.serveur_process.pid}")
             
                # Quand le processus se termine
                self.serveur_process.wait()
                self.log("📝 Serveur terminé")
                self.serveur_process = None
                self.status_var.set("Arrêté")
                self.pid_var.set("N/A")
                self.status_bar_var.set("Serveur arrêté")
                
            except Exception as e:
                self.log(f"❌ Erreur serveur: {e}")
                self.status_var.set("Erreur")
                self.status_bar_var.set("Erreur lors du démarrage du serveur")
        
        if self.serveur_process is None:
            threading.Thread(target=run_serveur, daemon=True).start()
        else:
            #pop up d'alerte
            messagebox.showwarning("Serveur", "Le serveur est déjà en cours d'exécution!")
    
    def lancer_client_simple(self):
        def run_client():
            self.client_counter += 1
            client_id = self.client_counter
            self.log(f"👤 Lancement du client {client_id}...")
            try:
                process = subprocess.Popen(["./client"], 
                                         stdout=subprocess.PIPE, 
                                         stderr=subprocess.STDOUT,
                                         text=True,
                                         bufsize=1,
                                         universal_newlines=True)
                
                # Créer une fenêtre popup pour ce client
                self.creer_fenetre_client(process, f"Client {client_id}")
                
            except Exception as e:
                self.log(f"❌ Erreur client {client_id}: {e}")
        
        threading.Thread(target=run_client, daemon=True).start()
    
    def lancer_clients_multiples(self):
        # Fenêtre pour demander le nombre de clients
        popup = tk.Toplevel(self.root)
        popup.title("Clients Multiples")
        popup.geometry("300x150")
        popup.transient(self.root)
        popup.grab_set()
        
        tk.Label(popup, text="Nombre de clients à lancer:", 
                font=('Arial', 12)).pack(pady=10)
        
        entry_frame = tk.Frame(popup)
        entry_frame.pack(pady=10)
        
        nombre_var = tk.StringVar(value="3")
        entry = tk.Entry(entry_frame, textvariable=nombre_var, 
                        font=('Arial', 12), width=10, justify=tk.CENTER)
        entry.pack()
        
        def valider():
            try:
                n = int(nombre_var.get())
                if n > 0 and n <= 20:  # Limiter à 20 clients max
                    popup.destroy()
                    self.lancer_n_clients(n)
                else:
                    messagebox.showerror("Erreur", "Nombre doit être entre 1 et 20")
            except ValueError:
                messagebox.showerror("Erreur", "Veuillez entrer un nombre valide")
        
        btn_frame = tk.Frame(popup)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Annuler", command=popup.destroy).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Lancer", command=valider, bg='green', fg='white').pack(side=tk.LEFT, padx=5)
        
        entry.focus()
        entry.select_range(0, tk.END)
    
    def lancer_n_clients(self, n):
        self.log(f"👥 Lancement de {n} clients...")
        
        for i in range(n):
            def run_client():
                self.client_counter += 1
                client_id = self.client_counter
                try:
                    process = subprocess.Popen(["./client"], 
                                             stdout=subprocess.PIPE, 
                                             stderr=subprocess.STDOUT,
                                             text=True,
                                             bufsize=1,
                                             universal_newlines=True)
                    
                    # Créer une fenêtre popup pour ce client avec son ID
                    self.creer_fenetre_client(process, f"Client {client_id}")
                    
                except Exception as e:
                    self.log(f"❌ Erreur client {client_id}: {e}")
            
            # Délai entre les lancements pour éviter les conflits
            threading.Timer(i * 0.5, run_client).start()
    
    def creer_fenetre_client(self, process, title_suffix=""):
        # Créer une fenêtre popup pour afficher la sortie du client
        popup = tk.Toplevel(self.root)
        popup.title(f"{title_suffix}" if title_suffix else "Client")
        popup.geometry("600x400")
        
        # Garder une référence
        self.client_windows.append(popup)
        
        # Frame pour le contenu
        content_frame = tk.Frame(popup)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Titre avec ID du client
        title_label = tk.Label(content_frame, 
                              text=f"👤 {title_suffix} (PID: {process.pid})",
                              font=('Arial', 14, 'bold'))
        title_label.pack(pady=(0, 10))
        
        # Zone de texte pour la sortie
        text_output = scrolledtext.ScrolledText(content_frame, height=15,
                                               font=('Consolas', 10))
        text_output.pack(fill=tk.BOTH, expand=True)
        
        # Bouton fermer
        btn_fermer = tk.Button(content_frame, text="Fermer", 
                              command=lambda: self.fermer_fenetre_client(popup, process))
        btn_fermer.pack(pady=10)
        
        def lire_sortie():
            for line in iter(process.stdout.readline, ''):
                if line.strip():
                    text_output.insert(tk.END, f"{line.strip()}\n")
                    text_output.see(tk.END)
                    popup.update()
            process.wait()
        
        # Démarrer le thread de lecture
        threading.Thread(target=lire_sortie, daemon=True).start()
        
        # Nettoyer quand la fenêtre se ferme
        popup.protocol("WM_DELETE_WINDOW", lambda: self.fermer_fenetre_client(popup, process))
    
    def fermer_fenetre_client(self, window, process):
        try:
            if process.poll() is None:  # Si le processus est encore en cours
                process.terminate()
        except:
            pass
        
        if window in self.client_windows:
            self.client_windows.remove(window)
        window.destroy()
    
    # def nettoyer_tubes(self):
    #     self.log("🧹 Nettoyage des tubes nommés...")
    #     try:
    #         os.system("rm -f /tmp/fifo1 /tmp/fifo2")
    #         self.log("✅ Tubes nettoyés")
    #     except Exception as e:
    #         self.log(f"❌ Erreur nettoyage: {e}")

if __name__ == "__main__":
    # Compilation des programmes C
    print("Compilation des programmes...")
    os.system("gcc -o serveur serveur.c")
    os.system("gcc -o client client.c")
    
    # Lancement de l'interface
    root = tk.Tk()
    app = TPInterface(root)
    root.mainloop()