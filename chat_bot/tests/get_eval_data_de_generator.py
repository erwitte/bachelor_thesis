evaluation_data_raw = [
    {
        "question": "Wie frage ich Urlaub an?",     #0
        "ground_truth": "Um Urlaub zu beantragen, musst du die Termine mit deinem Team kommunizieren und sie mit deinen anderen Terminen, wie Berufsschulterminen, koordinieren. " + 
                        "Dein Urlaub wird ungeprüft genehmigt, daher ist es wichtig, dass du selbst dafür sorgst, dass alle relevanten Personen informiert sind. Erstelle außerdem einen Termin für deinen Urlaub in deinem Kalender. " + 
                        "Wenn du Fragen hast, kannst du dich an deinen Coach wenden.",
    },
    {
        "question": "Wie viel Homeoffice ist zulässig?",  #1
        "ground_truth": "Es gilt ganz normal die 50 % Anwesenheitsquote."
    },
    {
        "question": "Was sind Team Tage?",  #2 
        "ground_truth": "Alle Academy Member und Coaches einer Gruppe sollen an diesem Tag möglichst vor Ort in OS bzw. HU arbeiten. " +
                        "Außerdem sollte eine gemeinsame Mittagspause organisiert werden.",
    },
    {
        "question": "Wie ist die Kernarbeitszeit?",  #3
        "ground_truth": "Die Kernarbeitszeiten sind von Montag bis Donnerstag von 10 Uhr bis 16 Uhr und am Freitag von 10 Uhr bis 14 Uhr.",
    },
    {
        "question": "Wird jquery empfohlen?",  #4
        "ground_truth": "jQuery wird bei basecom nicht empfohlen.",
    },
    {
        "question": "Was ist ein Jour Fix?",  #5
        "ground_truth": "Ein Jour Fixe ist ein fest vereinbarter, regelmäßig wiederkehrender Termin. In einem spezifischen Kontext, wie der Betreuung einer Bachelorarbeit, ist es ein wöchentlicher Termin mit einer Dauer von etwa " + 
                        "30 bis 60 Minuten, der sicherstellt, dass der interne Betreuer jede Woche Zeit für Fragen hat und Raum für Diskussionen über die wissenschaftlichen Aspekte der Arbeit bietet. Die Agenda für diesen Termin " + 
                        "umfasst Berichte über den Fortschritt seit dem letzten Treffen, Überprüfung und Anpassung des Zeitplans, Planung bis zum nächsten Treffen, Beantwortung von Fragen, Besprechung anstehender Abgaben und Termine, " + 
                        "sowie die Protokollierung der wichtigsten Punkte."
    },
    {
        "question": "Kann ich Hardware ausleihen?",  #6
        "ground_truth": "Ja, du kannst Hardware aus der Academy ausleihen. In der Academy befindet sich diverse Hardware, die für Abschlussarbeiten genutzt werden kann. Wenn du Hardware ausleihen möchtest, musst du dich " + 
                        "in die entsprechende Liste eintragen. Die Hardware befindet sich in Kartons in der Bibliothek der Academy. Stelle sicher, dass du die benötigte Hardware in der Academy Liste überprüfst, um zu sehen, ob sie " + 
                        "bereits vorhanden ist. Wenn die benötigte Hardware nicht verfügbar ist, wende dich bitte an den Director Academy.",
    },
    {
        "question": "Was muss ich bei Homeoffice beachten?",  #7
        "ground_truth": "Es gilt eine 50% Anwesenheitsquote. Teamtage finden in der Academy vor Ort statt.",
    },
    {
        "question": "Was sind Code Reviews?",  #8 
        "ground_truth": "Sobald du Code schreibst, sollte dieser nach dem Vier-Augen-Prinzip kontrolliert werden. Wende dich dafür an einen Mitarbeiter aus der Academy und vereinbare regelmäßig Termine für Code reviews."
    },
    {
        "question": "Was ist ein Standup?",  #9
        "ground_truth": "Dieser Termin dient für den schnellen Austausch innerhalb in der Academy. Ein Coach beginnt den Termin und erzähl kurz was zu seinem Tagesablauf. " +
                        "Danach wird das Wort an eine*n Teilnehmer*in weitergegeben und der Tagesablauf wird kurz beschrieben. Wenn bei der Bearbeitung der Aufgaben Probleme " + 
                        "aufgetreten sind, werden diese geschildert. Falls Probleme gelöst worden sind, wird die Lösung erklärt. Danach wird das Wort weitergegeben, bis alle " + 
                        "einmal dran sind. Am ersten Freitag im Monat findet das Standup in einer größeren Runde statt, um neue Kandidaten in der Academy willkommen zu heißen und Vorstellungsrunden durchzuführen.",
    },
    {
        "question": "Wie ist der vertragliche Ablauf wenn ich eine Abschlussarbeit schreibe?",  #10
        "ground_truth": "Vertraglich wird deine Abschlussarbeit sehr wahrscheinlich in mindestens zwei Verträge (jeweils für die Praxisphase bzw. das wissenschaftliche Projekt und die Bachelor- bzw. Masterarbeit) " + 
                        "unterteilt. Steht danach ein Berufseinstieg bei basecom an"
    },
    {
        "question": "Welche Standorte gibt es?",  #11
        "ground_truth": "basecom hat zwei Standorte, in Osnabrück und in Hanau. ",
    },
    {
        "question": "Was ist die Beratungszeit?",  #12
        "ground_truth": "Die Beratungszeit ist eine festgelegte Zeit, in der ein Coach für jegliche Fragen zur Verfügung steht. Sie bietet den perfekten Ort, um bei Problemen oder Fragen um Hilfe zu bitten. Während dieser Zeit wird " + 
                        "Slack Huddles genutzt, und der jeweilige Coach ist im Channel 'bsc-academy-beratungszeit' oder per Slack erreichbar. Teilnehmer können dem Huddle beitreten oder dem Coach eine Nachricht senden. Auch wenn der " +
                        "Huddle voll ist, haben nicht alle Teilnehmer eine Frage; viele hören zu und lernen aus den Fragen der anderen. Um das gesammelte Wissen zu konservieren, sollen die Fragen und Antworten in StackOverflow for " +
                        "Teams dokumentiert werden. Die Beratungszeit findet aktuell täglich statt, und es gibt auch eine separate Frontend-Beratungszeit. Es ist möglich, dass sich die Coaches gegenseitig vertreten, und die " + 
                        "Beratungszeit kann manchmal spontan ausfallen. Um die genauen Zeiten zu überprüfen, kann der 'basecom Academy Beratungszeit'-Kalender abonniert werden."
    },
    {
        "question": "Was sind Academy Coaches?",  #13   generiertes ergebnis ausbaufähig
        "ground_truth": "Die fachliche Führung übernimmt dein Academy Coach. Diese Person ist für deine fachliche Weiterentwicklung und deinen Lernfortschritt zuständig. " + 
                        "Die menschliche Führungsrolle wird durch den People Coach abgebildet. In dieser Funktion findest du die Verantwortung für dein persönliches " +
                        "Wohlbefinden, deine Gesundheit und persönliche Entwicklung"
    },
    {
        "question": "Wie lange sollte man in der Ausbildung am anderen Standort sein?",  #14
        "ground_truth": "Während der Ausbildung bei basecom sollten Azubis, einschließlich dualer Studierender, den anderen Standort für insgesamt mindestens 3 Wochen besuchen. Diese Zeit kann nach Belieben aufgeteilt werden, zum Beispiel in " +
                        "3x 1 Woche. Diese Regelung gilt für alle Azubis, die ihre Ausbildung ab dem 01.08.2024 starten."
    },
    {
        "question": "Muss man die Zeit am anderen Standort am Stück dort verbringen?",  #15
        "ground_truth": "Diese Zeit kann nach belieben aufgeteilt werden (z. B. 3x 1 Woche)."
    },
    {
        "question": "Wo finde ich die Apple Vision Pro?",  #16
        "ground_truth": "Die Apple Vision Pro befindet sich im Academy-Raum im 1. Obergeschoss (Markierung schwarz)."
    },
    {
        "question": "Was ist der Unterschied zwischen People Coach und Academy Coach?",  #17
        "ground_truth": "Der People Coach ist für dein persönliches Wohlbefinden, deine Gesundheit und persönliche Entwicklung zuständig, während der Academy Coach für deine fachliche Weiterentwicklung und deinen Lernfortschritt verantwortlich ist."
    },
    {
        "question": "Gibt es eine Liste mit Ideen/Beispielthemen für eine Abschlussarbeit?",  #18
        "ground_truth": "Ja, es gibt einen Ideenpool für Themen für mögliche Abschlussarbeiten bei basecom. Dieser Ideenpool ist in Confluence zu finden und enthält eine Liste von Themen, die für Abschlussarbeiten geeignet sind."
    },
    {
        "question": "Wie lange bleibt man in der Academy?",  #19
        "ground_truth": "Die Dauer des Aufenthalts in der Academy ist nicht festgelegt. Jeder Mensch hat sein eigenes Lerntempo, und es gibt keinen festen zeitlichen Rahmen für die Einarbeitung. Es wird betont, dass das Lernen in der Academy im eigenen Tempo erfolgen soll, um Inhalte langfristig aufzunehmen und zu verstehen."
    },
    {
        "question": "Wer ist aktuell in der Academy?",  #20
        "ground_truth": "Johan M. von Behren, Bao Tran, Lukas Meuser, Lena Wortmann, Patrick Kuipers, Marc Oldenkamp, Sid Wannink, Jacob Flender, Lukas Kremer, David Schiller, Lucius Weimer, Erik Witte, Mattis Rosenkranz, Finja Thiemann, Mathis Laake, Paul Hirche, Philip Jung, Carla Weidmann"
    },
    {
        "question": "Wer betreut die Academy aktuell?",  #21
        "ground_truth": "Johan M. von Behren macht die organisatorisch Führung, Bao Tran und Lukas Meuser machen die fachliche Führung, und Lena Wortmann ist People Coach."
    },
    {
        "question": "Wie kann überprüft werden, ob eine Datenbank in Docker-Containern läuft?",  #22
        "ground_truth": "Um zu überprüfen, ob eine Datenbank in Docker-Containern läuft, kann der Befehl 'docker ps' verwendet werden. Dieser Befehl zeigt alle aktiven Container an. Zusätzlich kann eine Verbindung zur Datenbank über eine IDE wie PHPStorm getestet werden. Wenn diese Verbindung erfolgreich ist, läuft die Datenbank."
    },
    {
        "question": "Wer ist die Zielgruppe des Schülerpraktikums?",  #23
        "ground_truth": "Die Zielgruppe des Schülerpraktikums sind Schüler im Alter zwischen 14 und 20 Jahren, die sich in der Klasse 9 bis 13 befinden."
    },
    {
        "question": "Was sind die Ziele der Schule beim Schülerpraktikum?",  #24
        "ground_truth": "Die Schüler sollen Einblicke in die Arbeitswelt erhalten, betriebliche Abläufe und Entscheidungsprozesse kennenlernen sowie die Zusammenarbeit im Betrieb erleben. Gleichzeitig unterstützt das Praktikum sie bei der beruflichen Orientierung, indem sie ihre eigenen Interessen, Stärken und Möglichkeiten besser einschätzen und verschiedene Ausbildungswege kennenlernen."
    },
    {
        "question": "Kann ich an Standups virtuell teilnehmen?",  #25
        "ground_truth": "Geht auch virtuell, wobei es natürlich am schönsten ist zumindest am großen standup in person teilzunehmen"
    },
    {
        "question": "Wie tracke ich meine Arbeitszeit?",  #26
        "ground_truth": "Um deine Arbeitszeit zu erfassen, kannst du das System 'Personio' verwenden, indem du 'stempelst'. Dies ist notwendig, um den gesetzlichen Bestimmungen zu genügen. Wenn du in der Berufsschule bist und die Unterrichtszeit weniger als 8 Stunden beträgt, aber dennoch als ganzer Arbeitstag zählt, solltest du einfach 8 Stunden für den entsprechenden Berufsschultag stempeln und als Projekt 'Berufsschule' eintragen." +
        "Falls du noch in der Academy bist, funktioniert das Stempeln nicht. In diesem Fall solltest du die Arbeitszeit manuell erfassen."
    },
    {
        "question": "Welcher Compiler wird für C verwendet?",  #27
        "ground_truth": "keine Informationen gefunden"
    },
    {
        "question": "Wie ist das Wetter in Osnabrück?",  #28
        "ground_truth": "keine Informationen gefunden"
    },
    {
        "question": "Wo ist der basecom Standort in Brüssel?", #29
        "ground_truth": "keine Informationen gefunden"
    },
]

def get_eval_data():
    return evaluation_data_raw
