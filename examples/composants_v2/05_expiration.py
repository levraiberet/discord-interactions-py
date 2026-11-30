"""Expiration : désactiver automatiquement les boutons après un délai.

/offre <secondes>   envoie une offre dont les boutons se désactivent seuls.
                    Chaque clic relance le minuteur (refresh).
"""

import os

import discord

from discord_interactions import (
    InteractionRouter,
    container,
    create_button,
    disable_all_by_message_id,
    get_original_response,
    respond_to_interaction,
)
from discord_interactions.slash import Integer, SlashManager, option

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)
router = InteractionRouter()

minuteurs = {}  # message_id -> DisableAllHandle


@slash.command(description="Offre à durée limitée")
@option(Integer("secondes", "Durée avant expiration", required=False, default=15, min_value=5, max_value=600))
async def offre(ctx, secondes):
    carte = (
        container(accent_color=0xED4245)
        .add(f"## Offre limitée\nLes boutons expirent dans **{secondes} s** sans activité.")
        .row(create_button("accepter", "Accepter", style="success"), create_button("refuser", "Refuser"))
    )
    await ctx.respond(components=[carte])

    message = await get_original_response(ctx.interaction)
    message_id = int(message["id"])
    minuteurs[message_id] = disable_all_by_message_id(ctx.channel, message_id, delay_ms=secondes * 1000)


@router.on("accepter")
@router.on("refuser")
async def choix(interaction, data, base_id):
    handle = minuteurs.get(interaction.message.id)
    if handle and handle.is_active():
        handle.refresh(15_000)
    await respond_to_interaction(interaction, f"Tu as cliqué sur « {base_id} ».", ephemeral=True)


@client.event
async def on_interaction(interaction: discord.Interaction):
    await router.handle(interaction)


client.run(os.environ["DISCORD_BOT_TOKEN"])
