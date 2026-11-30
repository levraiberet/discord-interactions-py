"""Boutons : styles, emojis, liens et données embarquées dans le custom_id.

/boutons  affiche un compteur ; chaque bouton transporte sa valeur dans son custom_id.
"""

import os

import discord

from discord_interactions import (
    InteractionRouter,
    create_action_row,
    create_button,
    create_link_button,
    update_message,
)
from discord_interactions.slash import SlashManager

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)
router = InteractionRouter()


def compteur(valeur: int) -> list:
    """Le custom_id porte la nouvelle valeur : aucun état à stocker côté bot.

    Deux boutons d'un même message ne peuvent pas avoir le même custom_id,
    d'où la clé ``b`` qui les distingue.
    """
    return [
        create_action_row(
            create_button("compteur", "−1", style="danger", data={"v": valeur - 1, "b": 1}),
            create_button("valeur", str(valeur), style="secondary", disabled=True),
            create_button("compteur", "+1", style="success", data={"v": valeur + 1, "b": 2}),
            create_button("compteur", "Remettre à zéro", emoji="🔄", data={"v": 0, "b": 3}),
        ),
        create_action_row(
            create_link_button("https://discord.com/developers/docs", "Documentation Discord", emoji="📘"),
        ),
    ]


@slash.command(description="Compteur à boutons")
async def boutons(ctx):
    await ctx.respond("Compteur :", components=compteur(0))


@router.on("compteur")
async def changer(interaction, data):
    await update_message(interaction, components=compteur(data["v"]))


@client.event
async def on_interaction(interaction: discord.Interaction):
    await router.handle(interaction)


client.run(os.environ["DISCORD_BOT_TOKEN"])
