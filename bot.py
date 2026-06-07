import discord
import os

intents = discord.Intents.default()
intents.members = True

client = discord.Client(intents=intents)

PSEUDO_FIXES = {
    771032361378512926: "M4hmoud La Diarrhée",
}

@client.event
async def on_ready():
    print(f"✅ Bot connecté : {client.user}")

@client.event
async def on_member_update(before, after):
    if after.id not in PSEUDO_FIXES:
        return
    pseudo_voulu = PSEUDO_FIXES[after.id]
    if after.display_name != pseudo_voulu:
        try:
            await after.edit(nick=pseudo_voulu, reason="Pseudo forcé")
            print(f"✅ Pseudo corrigé → {pseudo_voulu}")
        except discord.Forbidden:
            print("❌ Permissions insuffisantes")

import os
client.run(os.environ["MTUxMzAwNzgzOTQ1MzUxMTcyMQ.GoZgbx.B-uQoZ9VYe9JIGBTCmo5YnMyv4wFISU-mRPDT4"])
