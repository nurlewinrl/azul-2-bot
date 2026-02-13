# 🤖 Discord Bot - Multifunktionaler Moderation & Verwaltungsbot

Ein professioneller Discord-Bot mit umfangreichen Moderations-, Verwaltungs- und Fun-Features für deinen Discord-Server!

## ✨ Features

### ⚔️ Moderation
- **Ban/Kick** - User vom Server entfernen
- **Timeout** - User temporär stummschalten
- **Warn** - User warnen (per DM)
- **Warnings** - Warnungsverlauf anzeigen
- **Clear/Purge** - Nachrichten löschen

### ⚙️ Administration
- **Server Config** - Channels und Rollen konfigurieren
- **Slowmode** - Nachrichtenverzögerung einstellen
- **Lock/Unlock** - Channels sperren/entsperren
- **Announcements** - Professionelle Ankündigungen erstellen

### 🛡️ Automod (Einstellbar)
- **Anti-Spam** - Spam-Nachrichten blockieren
- **Anti-Links** - Links automatisch löschen
- **Anti-Invite** - Discord-Einladungen blockieren
- **Anti-Caps** - Übermäßige Großbuchstaben filtern
- **Anti-Mention** - Zu viele Mentions verhindern
- **Blacklist** - Verbotene Wörter filtern

### 🎭 Reaction Roles
- Erstelle Reaction Roles für automatische Rollenvergabe
- User können Rollen durch Reaktionen erhalten/entfernen

### ⏰ Reminders
- **Normale Reminders** - Einmalige Erinnerungen
- **Weekly Reminders** - Wöchentliche Erinnerungen

### 👋 Welcome/Goodbye
- Automatische Willkommensnachrichten
- Verabschiedungsnachrichten
- Auto-Rolle für neue Member

### 🎮 Fun Commands
- **Poll** - Umfragen erstellen
- **Timer** - Countdown-Timer
- **Suggest** - Vorschlagssystem mit Voting
- **Giveaway** - Giveaways mit automatischer Gewinnauswahl
- **8ball** - Magic 8-Ball Antworten

### 🔧 Utility
- **Help** - Umfassende Hilfe mit Kategorien
- **Ping** - Bot-Latenz prüfen
- **Info** - Bot-Informationen
- **ServerInfo** - Server-Details anzeigen
- **UserInfo** - User-Informationen
- **Avatar** - User-Avatar anzeigen

## 📦 Installation

### 1. Voraussetzungen
- Python 3.8 oder höher
- pip (Python Package Manager)

### 2. Bot Token erstellen

1. Gehe zu [Discord Developer Portal](https://discord.com/developers/applications)
2. Klicke auf "New Application"
3. Gib deinem Bot einen Namen
4. Gehe zu "Bot" im linken Menü
5. Klicke auf "Add Bot"
6. Unter "Token" klicke auf "Copy" um deinen Token zu kopieren
7. Aktiviere unter "Privileged Gateway Intents":
   - ✅ Presence Intent
   - ✅ Server Members Intent
   - ✅ Message Content Intent

### 3. Bot einladen

1. Gehe zu "OAuth2" → "URL Generator"
2. Wähle unter "Scopes":
   - ✅ bot
   - ✅ applications.commands
3. Wähle unter "Bot Permissions":
   - ✅ Administrator (oder spezifische Berechtigungen)
4. Kopiere die generierte URL und öffne sie im Browser
5. Wähle deinen Server aus und autorisiere den Bot

### 4. Installation

```bash
# 1. Installiere die Abhängigkeiten
pip install -r requirements.txt

# 2. Konfiguriere den Bot
# Öffne config.json und trage deinen Bot Token ein
{
    "token": "DEIN_BOT_TOKEN_HIER",
    "prefix": "!",
    "owner_id": null
}

# 3. Starte den Bot
python bot.py
```

## 🎯 Befehlsübersicht

### Moderation Commands (Erfordert Berechtigungen)

| Befehl | Beschreibung | Beispiel |
|--------|--------------|----------|
| `!ban @user [Grund]` | Bannt einen User | `!ban @User Spam` |
| `!kick @user [Grund]` | Kickt einen User | `!kick @User Warnung` |
| `!timeout @user Zeit Einheit [Grund]` | Timeout vergeben | `!timeout @User 10 m Spam` |
| `!warn @user [Grund]` | User warnen | `!warn @User Regelverstoß` |
| `!warnings [@user]` | Warnungen anzeigen | `!warnings @User` |
| `!clearwarnings @user` | Warnungen löschen | `!clearwarnings @User` |
| `!clear [Anzahl]` | Nachrichten löschen | `!clear 50` |
| `!purge @user [Anzahl]` | User-Nachrichten löschen | `!purge @User 10` |

### Admin Commands (Erfordert Administrator)

| Befehl | Beschreibung | Beispiel |
|--------|--------------|----------|
| `!config` | Zeigt Server-Config | `!config` |
| `!setwelcome [#channel]` | Welcome-Channel setzen | `!setwelcome #willkommen` |
| `!setgoodbye [#channel]` | Goodbye-Channel setzen | `!setgoodbye #verabschiedung` |
| `!setwelcomemsg [Text]` | Benutzerdefinierte Welcome-Nachricht | `!setwelcomemsg Willkommen {user} auf {server}!` |
| `!setgoodbyemsg [Text]` | Benutzerdefinierte Goodbye-Nachricht | `!setgoodbyemsg {username} hat uns verlassen!` |
| `!testwelcome` | Welcome-Nachricht testen | `!testwelcome` |
| `!testgoodbye` | Goodbye-Nachricht testen | `!testgoodbye` |
| `!setlog [#channel]` | Log-Channel setzen | `!setlog #logs` |
| `!setautorole @rolle` | Auto-Rolle setzen | `!setautorole @Member` |
| `!slowmode [Sekunden]` | Slowmode setzen | `!slowmode 5` |
| `!lock [#channel]` | Channel sperren | `!lock #chat` |
| `!unlock [#channel]` | Channel entsperren | `!unlock #chat` |
| `!announce #channel Text` | Ankündigung senden | `!announce #news Wichtige Info` |

### Automod Commands (Administrator)

| Befehl | Beschreibung | Beispiel |
|--------|--------------|----------|
| `!automod` | Config anzeigen | `!automod` |
| `!automod toggle` | Automod ein/aus | `!automod toggle` |
| `!automod antispam [true/false]` | Anti-Spam | `!automod antispam true` |
| `!automod antilinks [true/false]` | Anti-Links | `!automod antilinks true` |
| `!automod antiinvite [true/false]` | Anti-Invite | `!automod antiinvite true` |
| `!automod anticaps [true/false]` | Anti-Caps | `!automod anticaps true` |
| `!automod antimention [true/false]` | Anti-Mention | `!automod antimention true` |
| `!automod blacklist add/remove/list [Wort]` | Blacklist verwalten | `!automod blacklist add spam` |

### Reaction Roles (Administrator)

| Befehl | Beschreibung | Beispiel |
|--------|--------------|----------|
| `!reactionrole create #channel MessageID Emoji @Rolle` | Reaction Role erstellen | `!reactionrole create #rollen 123456789 ✅ @Verified` |
| `!reactionrole remove MessageID [Emoji]` | Reaction Role entfernen | `!reactionrole remove 123456789` |
| `!reactionrole list` | Alle Reaction Roles anzeigen | `!reactionrole list` |

### Reminders

| Befehl | Beschreibung | Beispiel |
|--------|--------------|----------|
| `!reminder set Zeit Einheit Text` | Erinnerung setzen | `!reminder set 30 m Meeting` |
| `!reminder list` | Erinnerungen anzeigen | `!reminder list` |
| `!reminder delete ID` | Erinnerung löschen | `!reminder delete abc123` |
| `!weeklyreminder set Tag Zeit Text` | Wöchentliche Erinnerung | `!weeklyreminder set Monday 10:00 Meeting` |
| `!weeklyreminder list` | Wöchentliche Erinnerungen | `!weeklyreminder list` |
| `!weeklyreminder delete ID` | Wöchentliche Erinnerung löschen | `!weeklyreminder delete xyz789` |

### Fun Commands

| Befehl | Beschreibung | Beispiel |
|--------|--------------|----------|
| `!poll Frage \| Option1 \| Option2` | Umfrage erstellen | `!poll Pizza oder Pasta? \| Pizza \| Pasta` |
| `!timer Sekunden [Text]` | Timer erstellen | `!timer 300 Pause vorbei!` |
| `!suggest Text` | Vorschlag einreichen | `!suggest Neuer Channel für Gaming` |
| `!giveaway Dauer Gewinner Preis` | Giveaway starten | `!giveaway 3600 1 Discord Nitro` |
| `!8ball Frage` | Magic 8-Ball | `!8ball Wird es morgen regnen?` |

### Utility Commands

| Befehl | Beschreibung | Beispiel |
|--------|--------------|----------|
| `!help [Kategorie]` | Hilfe anzeigen | `!help moderation` |
| `!ping` | Bot-Latenz | `!ping` |
| `!info` | Bot-Info | `!info` |
| `!serverinfo` | Server-Info | `!serverinfo` |
| `!userinfo [@user]` | User-Info | `!userinfo @User` |
| `!avatar [@user]` | Avatar anzeigen | `!avatar @User` |

## 🛠️ Konfiguration

### Server Setup

1. **Welcome/Goodbye Nachrichten einrichten:**
```bash
!setwelcome #willkommen
!setgoodbye #tschüss
!setautorole @Member
!testwelcome  # Test-Nachricht senden
```

**Benutzerdefinierte Nachrichten:**
Du kannst eigene Welcome/Goodbye-Nachrichten mit Platzhaltern erstellen:
```bash
# Welcome-Nachricht mit Platzhaltern
!setwelcomemsg Hey {user}! Willkommen auf **{server}**! Du bist Member #{count} 🎉

# Goodbye-Nachricht mit Platzhaltern  
!setgoodbyemsg Schade, dass **{username}** uns verlassen hat. Wir sind jetzt noch {count} Members.
```

**Verfügbare Platzhalter:**
- Welcome: `{user}` (Mention), `{username}` (Name), `{server}` (Servername), `{count}` (Member-Anzahl)
- Goodbye: `{username}` (Name), `{server}` (Servername), `{count}` (Member-Anzahl)

**Wichtig:** Bei Welcome-Nachrichten wird der User **automatisch markiert**, sodass er eine Benachrichtigung erhält!

2. **Automod konfigurieren:**
```bash
!automod toggle  # Aktivieren
!automod antispam true
!automod antiinvite true
!automod blacklist add spam
```

3. **Reaction Roles erstellen:**
```bash
# 1. Erstelle eine Nachricht im gewünschten Channel
# 2. Kopiere die Message ID (Rechtsklick → ID kopieren)
# 3. Erstelle Reaction Role:
!reactionrole create #rollen 1234567890 ✅ @Verified
```

## 📁 Projektstruktur

```
discord-bot/
├── bot.py                 # Hauptdatei
├── config.json           # Konfiguration
├── requirements.txt      # Dependencies
├── cogs/                 # Command-Module
│   ├── moderation.py     # Moderations-Befehle
│   ├── admin.py          # Admin-Befehle
│   ├── utility.py        # Utility-Befehle
│   ├── fun.py            # Fun-Befehle
│   ├── welcome.py        # Welcome/Goodbye
│   ├── automod.py        # Automod-System
│   ├── reactionroles.py  # Reaction Roles
│   └── reminders.py      # Erinnerungen
└── data/                 # Daten-Dateien
    ├── warnings.json
    ├── server_config.json
    ├── automod_config.json
    ├── reaction_roles.json
    ├── reminders.json
    └── weekly_reminders.json
```

## 🔒 Berechtigungen

Der Bot benötigt folgende Berechtigungen:
- **Nachrichten verwalten** - Für clear/purge
- **Rollen verwalten** - Für Reaction Roles
- **Mitglieder kicken** - Für kick Command
- **Mitglieder bannen** - Für ban Command
- **Mitglieder timeout geben** - Für timeout Command
- **Nachrichten lesen/senden** - Grundfunktionen
- **Reactions verwalten** - Für Reaction Roles
- **Eingebettete Links** - Für Embeds

## 🐛 Troubleshooting

### Bot startet nicht
- Prüfe ob der Token in `config.json` korrekt ist
- Stelle sicher, dass Python 3.8+ installiert ist
- Installiere alle Dependencies: `pip install -r requirements.txt`

### Bot reagiert nicht auf Befehle
- Prüfe ob der Bot online ist
- Stelle sicher, dass der Bot die "Message Content Intent" aktiviert hat
- Prüfe die Bot-Berechtigungen auf dem Server

### Reaction Roles funktionieren nicht
- Stelle sicher, dass die Bot-Rolle höher ist als die zu vergebenden Rollen
- Prüfe ob der Bot "Rollen verwalten" Berechtigung hat
- Stelle sicher, dass die Message ID korrekt ist

## 📝 Support & Beitragen

Bei Fragen oder Problemen:
1. Prüfe die Troubleshooting-Sektion
2. Stelle sicher, dass alle Berechtigungen korrekt sind
3. Überprüfe die Bot-Logs auf Fehler

## 📄 Lizenz

Dieses Projekt ist Open Source und kann frei verwendet werden.

---

**Viel Spaß mit deinem Discord Bot! 🎉**
