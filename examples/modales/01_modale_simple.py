"""Modale simple : ouvrir un formulaire et lire les réponses.

/suggestion  ouvre une modale ; la soumission est routée par InteractionRouter.modal().
"""

import os

import discord

from discord_interactions import (
    InteractionRouter,
    ModalBuilder,
    container,
    respond_to_interaction,
    separator,
)
from discord_interactions.slash import SlashManager

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)
router = InteractionRouter()


@slash.command(description="Proposer une idée")
async def suggestion(ctx):
    modale = (
        ModalBuilder("suggestion", "Nouvelle suggestion")
        .text_input("titre", "Titre", placeholder="En une phrase", max_length=80)
        .paragraph("details", "Détails", "Explique ton idée", min_length=20, max_length=1000)
    )
    await ctx.send_modal(modale)


@router.modal("suggestion")
async def recevoir(interaction, valeurs):
    carte = (
        container(accent_color=0x5865F2)
        .add(f"## 💡 {valeurs['titre']}")
        .add(separator())
        .add(valeurs["details"])
        .add(f"-# Proposée par {interaction.user.mention}")
    )
    await respond_to_interaction(interaction, components=[carte])


@client.event
async def on_interaction(interaction: discord.Interaction):
    await router.handle(interaction)


client.run(os.environ["DISCORD_BOT_TOKEN"])
