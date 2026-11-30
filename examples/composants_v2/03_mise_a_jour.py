"""Mise à jour ciblée des composants d'un message existant.

/interrupteurs  envoie un panneau d'interrupteurs :
  - un clic bascule uniquement le bouton cliqué           (row_update)
  - « Tout couper » modifie toute une rangée              (row_update)
  - « Retirer le chauffage » supprime un bouton           (remove_component)
    puis désactive et renomme le bouton cliqué            (update_component)
"""

import os

import discord

from discord_interactions import (
    InteractionRouter,
    container,
    create_button,
    defer_interaction,
    remove_component,
    row_update,
    update_component,
)
from discord_interactions.slash import SlashManager

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)
router = InteractionRouter()

ALLUME, ETEINT = 3, 2  # styles Success et Secondary


@slash.command(description="Panneau d'interrupteurs")
async def interrupteurs(ctx):
    panneau = (
        container(accent_color=0x2B2D31)
        .add("## Maison connectée")
        .row(
            create_button("inter_lumiere", "Lumière", style=ETEINT),
            create_button("inter_musique", "Musique", style=ETEINT),
            create_button("inter_chauffage", "Chauffage", style=ETEINT),
        )
        .row(
            create_button("tout_couper", "Tout couper", style="danger"),
            create_button("retirer", "Retirer le chauffage"),
        )
    )
    await ctx.respond(components=[panneau])


@router.fallback
async def basculer(interaction, data, base_id):
    if not base_id.startswith("inter_"):
        return
    await defer_interaction(interaction, update=True)

    def inverser(bouton: dict) -> dict:
        if bouton.get("custom_id") == base_id:
            bouton["style"] = ETEINT if bouton["style"] == ALLUME else ALLUME
        return bouton

    # Sélectionne la rangée qui contient le bouton cliqué
    await row_update(interaction.message, base_id, inverser)


@router.on("tout_couper")
async def tout_couper(interaction):
    await defer_interaction(interaction, update=True)

    def couper(bouton: dict) -> dict:
        bouton["style"] = ETEINT
        return bouton

    await row_update(interaction.message, "inter_lumiere", couper)


@router.on("retirer")
async def retirer(interaction):
    await defer_interaction(interaction, update=True)
    await remove_component(interaction.message, "inter_chauffage")
    await update_component(interaction.message, "retirer", {"disabled": True, "label": "Chauffage retiré"})


@client.event
async def on_interaction(interaction: discord.Interaction):
    await router.handle(interaction)


client.run(os.environ["DISCORD_BOT_TOKEN"])
