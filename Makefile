CC = gcc
CFLAGS = -Wall -g
TARGETS = serveur client
SOURCES = serveur.c client.c
HEADERS = serv_cli_fifo.h Handlers_Serv.h Handlers_Cli.h

all: $(TARGETS)

serveur: serveur.c $(HEADERS)
	$(CC) $(CFLAGS) -o serveur serveur.c

client: client.c $(HEADERS)
	$(CC) $(CFLAGS) -o client client.c

clean:
	rm -f $(TARGETS)
	rm -f /tmp/fifo1 /tmp/fifo2

test: all
	@echo "Test du système client-serveur"
	@echo "Lancez './serveur' dans un terminal et './client' dans un autre"

.PHONY: all clean test