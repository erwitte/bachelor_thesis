evaluation_data_raw = [
    {
        "question": "How do I request vacation?",     #0
        "ground_truth": "Um Urlaub zu beantragen, musst du die Termine mit deinem Team kommunizieren und sie mit deinen anderen Terminen, wie Berufsschulterminen, koordinieren. " +
                        "Dein Urlaub wird ungeprüft genehmigt, daher ist es wichtig, dass du selbst dafür sorgst, dass alle relevanten Personen informiert sind. Erstelle außerdem einen Termin für deinen Urlaub in deinem Kalender. " +
                        "Wenn du Fragen hast, kannst du dich an deinen Coach wenden.",
    },
    {
        "question": "How much home office is allowed?",  #1  0 - retrieval
        "ground_truth": "Es gilt ganz normal die 50 % Anwesenheitsquote."
    },
    {
        "question": "What are Team Days?",  #2  -- generator kacke
        "ground_truth": "Alle Academy Member und Coaches einer Gruppe sollen an diesem Tag möglichst vor Ort in OS bzw. HU arbeiten. " +
                        "Außerdem sollte eine gemeinsame Mittagspause organisiert werden.",
    },
    {
        "question": "What are the core working hours?",  #3
        "ground_truth": "Die Kernarbeitszeiten sind von Montag bis Donnerstag von 10 Uhr bis 16 Uhr und am Freitag von 10 Uhr bis 14 Uhr.",
    },
    {
        "question": "Is jQuery recommended?",  #4
        "ground_truth": "jQuery wird bei basecom nicht empfohlen.",
    },
    {
        "question": "What is a Jour Fixe?",  #5
        "ground_truth": "Ein Jour Fixe ist ein fest vereinbarter, regelmäßig wiederkehrender Termin. In einem spezifischen Kontext, wie der Betreuung einer Bachelorarbeit, ist es ein wöchentlicher Termin mit einer Dauer von etwa " +
                        "30 bis 60 Minuten, der sicherstellt, dass der interne Betreuer jede Woche Zeit für Fragen hat und Raum für Diskussionen über die wissenschaftlichen Aspekte der Arbeit bietet. Die Agenda für diesen Termin " +
                        "umfasst Berichte über den Fortschritt seit dem letzten Treffen, Überprüfung und Anpassung des Zeitplans, Planung bis zum nächsten Treffen, Beantwortung von Fragen, Besprechung anstehender Abgaben und Termine, " +
                        "sowie die Protokollierung der wichtigsten Punkte."
    },
    {
        "question": "Can I borrow hardware?",  #6
        "ground_truth": "Ja, du kannst Hardware aus der Academy ausleihen. In der Academy befindet sich diverse Hardware, die für Abschlussarbeiten genutzt werden kann. Wenn du Hardware ausleihen möchtest, musst du dich " +
                        "in die entsprechende Liste eintragen. Die Hardware befindet sich in Kartons in der Bibliothek der Academy. Stelle sicher, dass du die benötigte Hardware in der Academy Liste überprüfst, um zu sehen, ob sie " +
                        "bereits vorhanden ist. Wenn die benötigte Hardware nicht verfügbar ist, wende dich bitte an den Director Academy.",
    },
    {
        "question": "What do I need to consider for home office?",  #7
        "ground_truth": "Es gilt eine 50% Anwesenheitsquote. Teamtage finden in der Academy vor Ort statt.",
    },
    {
        "question": "What are Code Reviews?",  #8
        "ground_truth": "Sobald du Code schreibst, sollte dieser nach dem Vier-Augen-Prinzip kontrolliert werden. Wende dich dafür an einen Mitarbeiter aus der Academy und vereinbare regelmäßig Termine für Code reviews."
    },
    {
        "question": "What is a Standup?",  #9
        "ground_truth": "Dieser Termin dient für den schnellen Austausch innerhalb in der Academy. Ein Coach beginnt den Termin und erzähl kurz was zu seinem Tagesablauf. " +
                        "Danach wird das Wort an eine*n Teilnehmer*in weitergegeben und der Tagesablauf wird kurz beschrieben. Wenn bei der Bearbeitung der Aufgaben Probleme " +
                        "aufgetreten sind, werden diese geschildert. Falls Probleme gelöst worden sind, wird die Lösung erklärt. Danach wird das Wort weitergegeben, bis alle " +
                        "einmal dran sind. Am ersten Freitag im Monat findet das Standup in einer größeren Runde statt, um neue Kandidaten in der Academy willkommen zu heißen und Vorstellungsrunden durchzuführen.",
    },
    {
        "question": "What is the contractual process when I write a thesis?",  #10
        "ground_truth": "Vertraglich wird deine Abschlussarbeit sehr wahrscheinlich in mindestens zwei Verträge (jeweils für die Praxisphase bzw. das wissenschaftliche Projekt und die Bachelor- bzw. Masterarbeit) " +
                        "unterteilt. Steht danach ein Berufseinstieg bei basecom an"
    },
    {
        "question": "Which locations are there?",  #11
        "ground_truth": "basecom hat zwei Standorte, in Osnabrück und in Hanau. ",
    },
    {
        "question": "What is the consultation time?",  #12
        "ground_truth": "Die Beratungszeit ist eine festgelegte Zeit, in der ein Coach für jegliche Fragen zur Verfügung steht. Sie bietet den perfekten Ort, um bei Problemen oder Fragen um Hilfe zu bitten. Während dieser Zeit wird " +
                        "Slack Huddles genutzt, und der jeweilige Coach ist im Channel 'bsc-academy-beratungszeit' oder per Slack erreichbar. Teilnehmer können dem Huddle beitreten oder dem Coach eine Nachricht senden. Auch wenn der " +
                        "Huddle voll ist, haben nicht alle Teilnehmer eine Frage; viele hören zu und lernen aus den Fragen der anderen. Um das gesammelte Wissen zu konservieren, sollen die Fragen und Antworten in StackOverflow for " +
                        "Teams dokumentiert werden. Die Beratungszeit findet aktuell täglich statt, und es gibt auch eine separate Frontend-Beratungszeit. Es ist möglich, dass sich die Coaches gegenseitig vertreten, und die " +
                        "Beratungszeit kann manchmal spontan ausfallen. Um die genauen Zeiten zu überprüfen, kann der 'basecom Academy Beratungszeit'-Kalender abonniert werden."
    },
    {
        "question": "What are Academy Coaches?",  #13   generiertes ergebnis ausbaufähig
        "ground_truth": "Die fachliche Führung übernimmt dein Academy Coach. Diese Person ist für deine fachliche Weiterentwicklung und deinen Lernfortschritt zuständig. " +
                        "Die menschliche Führungsrolle wird durch den People Coach abgebildet. In dieser Funktion findest du die Verantwortung für dein persönliches " +
                        "Wohlbefinden, deine Gesundheit und persönliche Entwicklung"
    },
    {
        "question": "How long should one be at the other location during the training?",  #14
        "ground_truth": "Während der Ausbildung bei basecom sollten Azubis, einschließlich dualer Studierender, den anderen Standort für insgesamt mindestens 3 Wochen besuchen. Diese Zeit kann nach Belieben aufgeteilt werden, zum Beispiel in " +
                        "3x 1 Woche. Diese Regelung gilt für alle Azubis, die ihre Ausbildung ab dem 01.08.2024 starten."
    },
    {
        "question": "Does one have to spend the time at the other location all at once?",  #15
        "ground_truth": "Diese Zeit kann nach belieben aufgeteilt werden (z. B. 3x 1 Woche)."
    },
    {
        "question": "Where can I find the Apple Vision Pro?",  #16
        "ground_truth": "Die Apple Vision Pro befindet sich im Academy-Raum im 1. Obergeschoss (Markierung schwarz)."
    },
    # Apple Vision Pro   https://basecom-gmbh.atlassian.net/wiki/spaces/BA/pages/219578978/Umgang+mit+dem+Apple+Vision+Pro
]

def get_eval_data():
    return evaluation_data_raw