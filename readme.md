# Projekthinweise

Dieses Dokument enthält die wesentlichen Schritte zur Einrichtung und Ausführung des Projektes.

## Voraussetzungen

1.  **Python Version**: Für die Python-Teilprojekte wird die Python Version 3.10 oder höher benötigt.
    *   Installationsanleitung: (https://www.python.org/)

2. **Ollama Installation**: Für den Chatbot wird das externe Programm Ollama benötigt.
    *   Installationsanleitung: (https://www.centron.de/en/tutorial/ollama-installation-guide-run-llms-locally-on-linux-windows-macos/)

## Setup

3.  **Abhängigkeiten installieren**: Navigieren Sie in das Verzeichnis des jeweiligen Teilprojekts und führen Sie folgenden Befehl aus, um die Abhängigkeiten zu installieren (ausgenommen control/frontend):
    ```bash
    pip install
    ```
    Wiederholen Sie diesen Schritt für alle relevanten Teilprojekte.

    Navigieren Sie nun in das Verzeichnis control/frontend und führen den folgenden Befehl aus:
    ``bash
    npm install
    ```

## Ausführung des Chatbots

4. **Ollama starten**: Führen Sie folgenden Befehl im Terminal aus:
    ```bash
    ollama run jina-embeddings-v2-base-de
    ```
5.  **PostgreSQL-Container starten**: Stellen Sie sicher, dass Ihr PostgreSQL-Datenbankcontainer aktiv ist und läuft.
6.  **Backend starten**: Führen Sie den folgenden Befehl im  Verzeichnis control/backend aus:
    ```bash
    uvicorn control_backend:app --reload
    ```
7. **Frontend starten**: Führen Sie den folgenden Befehl im Verzeichnus control/frontend aus:
    ```bash
    npm run dev
    ```
8. **Teilprojekte starten**: Navigieren Sie im Browser zu "http://localhost:5173/" und starten den Chatbot bzw. die Parser.