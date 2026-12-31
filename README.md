# Readme MD
## 1. Zweck diueses Projekts
### 1.1: Was macht dieses Projekt?
    - Das Projekt simuliert einen Bateriesimulator. Die String befehle werden via TCP von einem client an einen Server (server.py) gesendet. Der Server esndelt die empfangenen Bytes in einen String und sendet die Befehle an die Gerätelogik (device.py) Diese verabreitet die Befehle und antwortet dem Server intern. Der Server wandelt die Antwort und sendet sie dem client via TCP zurück.
### 1.2: Wie startet man Server und Client?
    - Naviegiere mittels Teminal in den Projektordner. Der Server wird mit dem Befehl "uv run Python -m lvtester.server" gestartet. 
    - Navigiere mit einem weiteren Terminal in den gleichen Ordner und rufe den client mit dem Befehl "uv run clioent.py" auf.

### 1.3: Welche Befehle gibt es? 
    - es lässt sich die IDs des Geräts abfragen (*IDN?)
    - Dei Spannung kann innerhalb Ihrer Grenzen gesetzt werden. (VOLT xx)
    - Die aktuelle Spannung kann abgefragt werden. (VOLT?)
    - Der Output kann ein- und ausgeschalten werden. (OUTP ON/OFF)
    - Das Strom Limit kann gersetzt werden (CURR xy)

### 1.4:
    - Der code ist in 2 Teile Aufegteilt:
        a. Server: Empfängt Befehle eines clients via TCP, konvertiert diese in Strings und und lietet sie an die Gerätelogik weiter. Erhält die Antwort des Device und sendet sie an den client via TCP zurücksie
        b. Gerätelogik (Empfängt Befehle, verabeitet diese und Antwortet)

    - Damit ist du Zuständigkeit der Aufgaben klar getrennt.

