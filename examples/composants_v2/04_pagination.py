"""Pagination sans état : la page courante voyage dans le custom_id.

/liste  affiche une liste de 30 éléments, 5 par page.
"""

import os

import discord

from discord_interactions import (
    InteractionRouter,
    container,
    create_button,
    separator,
    update_message,
)
from discord_interactions.slash import SlashManager

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)
router = InteractionRouter()

ELEMENTS = [f"Élément n°{i}" for i in range(1, 31)]
PAR_PAGE = 5
PAGES = (len(ELEMENTS) + PAR_PAGE - 1) // PAR_PAGE


def page(numero: int) -> dict:
    debut = numero * PAR_PAGE
    lignes = "\n".join(f"• {e}" for e in ELEMENTS[debut : debut + PAR_PAGE])
    return (
        container(accent_color=0xEB459E)
        .add(f"## Liste — page {numero + 1}/{PAGES}")
        .add(separator())
        .add(lignes)
        .row(
            create_button("page", "⏮", style="secondary", data={"p": 0, "b": 0}, disabled=numero == 0),
            create_button("page", "◀", data={"p": numero - 1, "b": 1}, disabled=numero == 0),
            create_button("page", "▶", data={"p": numero + 1, "b": 2}, disabled=numero == PAGES - 1),
            create_button(
                "page", "⏭", style="secondary", data={"p": PAGES - 1, "b": 3}, disabled=numero == PAGES - 1
            ),
        )
        .build()
    )


@slash.command(description="Liste paginée")
async def liste(ctx):
    await ctx.respond(components=[page(0)])


@router.on("page")
async def changer_page(interaction, data):
    await update_message(interaction, components=[page(data["p"])])


@client.event
async def on_interaction(interaction: discord.Interaction):
    await router.handle(interaction)


client.run(os.environ["DISCORD_BOT_TOKEN"])
