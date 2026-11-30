"""Bot minimal : une commande slash, un bouton, une réponse.

/bonjour  envoie un message avec un bouton ; le clic met le message à jour.

Lancer :  DISCORD_BOT_TOKEN=... python examples/bases/01_bot_minimal.py
Option :  DISCORD_GUILD_ID=...  synchronise les commandes sur un seul serveur (instantané).
"""

import os

import discord

from discord_interactions import (
    InteractionRouter,
    create_action_row,
    create_button,
    update_message,
)
from discord_interactions.slash import SlashManager

GUILD_ID = os.getenv("DISCORD_GUILD_ID")

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client, default_guilds=[int(GUILD_ID)] if GUILD_ID else None)
router = InteractionRouter()


@slash.command(description="Dit bonjour")
async def bonjour(ctx):
    bouton = create_button("salut", "Me saluer", style="success", emoji="👋")
    await ctx.respond(f"Bonjour {ctx.user.mention} !", components=[create_action_row(bouton)])


@router.on("salut")
async def salut(interaction):
    await update_message(interaction, content=f"{interaction.user.mention} te salue aussi 👋", components=[])


@client.event
async def on_interaction(interaction: discord.Interaction):
    await router.handle(interaction)


@client.event
async def on_ready():
    print(f"Connecté en tant que {client.user}")


client.run(os.environ["DISCORD_BOT_TOKEN"])
