import discord
from discord.ext import commands
import json
import os
import asyncio
from datetime import datetime

# Intents konfigurieren
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
intents.reactions = True

class DiscordBot(commands.Bot):
    def __init__(self):
        super().__init__(
            command_prefix='!',
            intents=intents,
            help_command=None
        )
        
    async def setup_hook(self):
        # Lade alle Cogs
        cogs = [
            'cogs.moderation',
            'cogs.admin',
            'cogs.utility',
            'cogs.fun',
            'cogs.welcome',
            'cogs.automod',
            'cogs.reactionroles',
            'cogs.reminders'
        ]
        
        for cog in cogs:
            try:
                await self.load_extension(cog)
                print(f'✅ Loaded {cog}')
            except Exception as e:
                print(f'❌ Failed to load {cog}: {e}')
    
    async def on_ready(self):
        print(f'🤖 Bot ist online als {self.user}')
        print(f'📊 In {len(self.guilds)} Servern')
        print('─' * 50)
        
        # Status setzen
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="!help | Verwaltung & Moderation"
            )
        )

def main():
    # Lade Bot Token
    if not os.path.exists('config.json'):
        print('❌ config.json nicht gefunden!')
        print('Erstelle eine config.json mit deinem Bot Token:')
        print('{"token": "DEIN_BOT_TOKEN_HIER"}')
        return
    
    with open('config.json', 'r') as f:
        config = json.load(f)
    
    if 'token' not in config or config['token'] == 'DEIN_BOT_TOKEN_HIER':
        print('❌ Bitte trage deinen Bot Token in config.json ein!')
        return
    
    # Erstelle notwendige Verzeichnisse
    os.makedirs('data', exist_ok=True)
    
    # Starte Bot
    bot = DiscordBot()
    bot.run(config['token'])

if __name__ == '__main__':
    main()
