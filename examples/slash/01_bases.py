"""Commandes slash : déclaration, réponse et réponse éphémère.

/ping        latence du bot
/salut nom   salue quelqu'un
/serveur     infos sur le serveur (éphémère par défaut)
"""

import os

import discord

from discord_interactions import container, separator
from discord_interactions.slash import SlashManager, String, option

GUILD_ID = os.getenv("DISCORD_GUILD_ID")

client = discord.Client(intents=discord.Intents.default())
# default_guilds : synchronisation instantanée sur un serveur de test
slash = SlashManager(client, default_guilds=[int(GUILD_ID)] if GUILD_ID else None)


@slash.command(description="Latence du bot")
async def ping(ctx):
    await ctx.respond(f"Pong ! {ctx.bot.latency * 1000:.0f} ms")


@slash.command(description="Saluer quelqu'un")
@option(String("nom", "Nom de la personne", max_length=32))
async def salut(ctx, nom):
    await ctx.respond(f"Bonjour **{nom}** 👋, de la part de {ctx.user.mention}")


@slash.command(description="Informations sur le serveur", ephemeral=True)
async def serveur(ctx):
    if ctx.guild is None:
        await ctx.respond("Cette commande s'utilise dans un serveur.")
        return
    g = ctx.guild
    carte = (
        container(accent_color=0xEB459E)
        .add(f"## {g.name}")
        .add(separator())
        .add(f"**Membres** : {g.member_count}\n**Salons** : {len(g.channels)}\n**Rôles** : {len(g.roles)}")
        .add(f"-# Créé le {g.created_at:%d/%m/%Y}")
    )
    await ctx.respond(components=[carte])


@client.event
async def on_ready():
    print(f"Connecté : {client.user} — commandes : {[c.name for c in slash.get_all_commands()]}")


client.run(os.environ["DISCORD_BOT_TOKEN"])
