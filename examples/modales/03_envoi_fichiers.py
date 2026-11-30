"""Envoi de fichiers par modale (File Upload) puis republication dans un container.

/portfolio  ouvre une modale qui accepte jusqu'à 4 images ;
            les images reçues sont republiées dans une galerie.
"""

import os

import discord

from discord_interactions import (
    InteractionRouter,
    ModalBuilder,
    container,
    defer_interaction,
    mediaGallery,
    send_followup,
)
from discord_interactions.slash import SlashManager

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)
router = InteractionRouter()


@slash.command(description="Partager des images")
async def portfolio(ctx):
    modale = (
        ModalBuilder("portfolio", "Mon portfolio")
        .text_input("titre", "Titre", max_length=60)
        .file_upload("images", "Images", "PNG, JPG, GIF ou WebP", max_values=4, file_types=["image"])
    )
    await ctx.send_modal(modale)


@router.modal("portfolio")
async def publier(interaction, valeurs):
    await defer_interaction(interaction)

    pieces = valeurs.attachments("images")
    fichiers = [await piece.to_file() for piece in pieces]
    galerie = mediaGallery(*(f"attachment://{f.filename}" for f in fichiers))

    carte = (
        container(accent_color=0x5865F2)
        .add(f"## {valeurs['titre']}\n-# par {interaction.user.mention}")
        .add(galerie)
    )
    await send_followup(interaction, components=[carte], files=fichiers)


@client.event
async def on_interaction(interaction: discord.Interaction):
    await router.handle(interaction)


client.run(os.environ["DISCORD_BOT_TOKEN"])
