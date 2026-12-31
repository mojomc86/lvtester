# Readme MD

## 1. Zweck dieses Projekts

### 1.1: Was macht dieses Projekt?

– Das Projekt simuliert einen Batteriesimulator. Die String-Befehle werden via TCP von einem Client an einen Server (server.py) gesendet. Der Server wandelt die empfangenen Bytes in einen String um und sendet die Befehle an die Gerätelogik (device.py). Diese verarbeitet die Befehle und antwortet dem Server intern. Der Server wandelt die Antwort und sendet sie dem Client via TCP zurück.

### 1.2: Wie startet man Server und Client?

– Navigiere mittels Terminal in den Projektordner. Der Server wird mit dem Befehl "uv run Python –m lvtester.server" gestartet. 
– Navigiere mit einem weiteren Terminal in den gleichen Ordner und rufe den Client mit dem Befehl "uv run client.py" auf.

### 1.3: Welche Befehle gibt es? 

- es lässt sich die IDs des Geräts abfragen (*IDN?)
– Die Spannung kann innerhalb Ihrer Grenzen gesetzt werden. (VOLT xx)
– Die aktuelle Spannung kann abgefragt werden. (VOLT?)
– Der Output kann ein- und ausgeschaltet werden. (OUTP ON/OFF)
– Das Stromlimit kann ersetzt werden (CURR:LIM xy).

### 1.4: Wie ist der Code aufgeteilt und warum?

– Der Code ist in 2 Teile aufgeteilt:
a. Server: Empfängt Befehle eines Clients via TCP, konvertiert diese in Strings und leitet sie an die Gerätelogik weiter. Erhält die Antwort des Device und sendet sie an den Client via TCP zurück.
b. Gerätelogik (empfängt Befehle, verarbeitet diese und antwortet)
– Damit ist die Zuständigkeit der Aufgaben klar getrennt.


