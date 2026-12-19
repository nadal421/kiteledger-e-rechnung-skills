# E-Rechnung Skills für Claude

**Kostenlose Claude-Skills rund um die E-Rechnung in Deutschland:** Pflicht prüfen, Format wählen, Rechnungen auf Pflichtangaben prüfen, Leitweg-IDs prüfen und empfangene XRechnungen lesen. Von [KiteLedger](https://kiteledger.de/?utm_source=github&utm_medium=readme&utm_campaign=e-rechnung-skills).

*English below.*

## Die Skills

| Skill | Was er macht | Beispiel |
|---|---|---|
| [`e-rechnung-pflicht-check`](skills/e-rechnung-pflicht-check/SKILL.md) | Ab wann Sie E-Rechnungen empfangen und ausstellen müssen (2025/2027/2028), mit Ausnahmen | „Muss ich als Freiberufler 2027 E-Rechnungen schreiben?“ |
| [`zugferd-oder-xrechnung`](skills/zugferd-oder-xrechnung/SKILL.md) | Das passende Format und ZUGFeRD-Profil für Ihren Empfänger | „Mein Kunde ist eine Stadtverwaltung. Was brauche ich?“ |
| [`rechnung-pflichtangaben-pruefen`](skills/rechnung-pflichtangaben-pruefen/SKILL.md) | Prüft eine Rechnung auf die Pflichtangaben nach § 14 UStG und die Daten für EN 16931 | „Ist diese Rechnung vollständig?“ (PDF anhängen) |
| [`leitweg-id-pruefen`](skills/leitweg-id-pruefen/SKILL.md) | Erklärt die Leitweg-ID und prüft Aufbau und Prüfziffer | „Ist 04011000-1234512345-06 gültig?“ |
| [`e-rechnung-lesen`](skills/e-rechnung-lesen/SKILL.md) | Macht aus einer empfangenen XRechnung oder ZUGFeRD-Rechnung eine verständliche Zusammenfassung | „Was steht in dieser XML-Rechnung?“ (Datei anhängen) |

## Installieren

**Claude Code (als Plugin):**
```
/plugin marketplace add nadal421/kiteledger-e-rechnung-skills
/plugin install e-rechnung@kiteledger
```

**Claude Code (einzelne Skills):** Den gewünschten Ordner aus `skills/` nach `~/.claude/skills/` kopieren.

**Claude.ai und Claude Desktop:** Den Ordner eines Skills als ZIP packen und in Claude unter **Einstellungen → Skills** hochladen (je nach Tarif verfügbar).

**Andere Agenten:** Jede `SKILL.md` ist normales Markdown. Kopieren Sie den Inhalt in die Anweisungen Ihres Agenten.

## Aus PDF wird E-Rechnung

Die Skills erklären und prüfen. Wenn Sie Ihre Rechnungen in Word, Excel oder einem einfachen Programm schreiben und daraus eine echte E-Rechnung brauchen: [KiteLedger](https://kiteledger.de/?utm_source=github&utm_medium=readme&utm_campaign=e-rechnung-skills) wandelt Ihre PDF-Rechnung in ZUGFeRD (EN 16931) oder XRechnung um und prüft das Ergebnis gegen XSD und Schematron. 3 Umwandlungen pro Monat sind kostenlos, ohne Registrierung.

## Hinweis

Diese Skills geben eine allgemeine und technische Einordnung. Sie sind keine Steuer- oder Rechtsberatung. Stand der Regeln: Wachstumschancengesetz, Dezember 2026.

---

## English

**Free Claude skills for German e-invoicing:** check whether the e-invoice obligation applies, choose between ZUGFeRD and XRechnung, check an invoice for mandatory fields, validate a Leitweg-ID, and read received XRechnungs in plain language. By [KiteLedger](https://kiteledger.de/en?utm_source=github&utm_medium=readme&utm_campaign=e-rechnung-skills).

The skills answer in the user's language (German or English). Install them the same way as above. KiteLedger converts an existing PDF invoice into a ZUGFeRD (EN 16931) or XRechnung e-invoice and validates it. 3 conversions per month are free, without sign-up.

Not tax or legal advice.

## License

MIT, see [LICENSE](LICENSE). Pull requests are welcome, especially corrections when the rules change.
