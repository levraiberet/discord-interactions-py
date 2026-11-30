"""Médias et fichiers : galerie, miniature, fichier joint et spoiler.

/galerie   affiche une galerie d'images.
/rapport   joint un fichier texte et l'affiche dans un composant File.
"""

import io
import os

import discord

from discord_interactions import container, mediaGallery, separator
from discord_interactions.slash import SlashManager

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)

IMAGES = [
    "https://picsum.photos/id/10/800/500",
    "https://picsum.photos/id/20/800/500",
    "https://picsum.photos/id/30/800/500",
]


@slash.command(description="Galerie d'images")
async def galerie(ctx):
    galerie = mediaGallery(*IMAGES).add(
        "https://picsum.photos/id/40/800/500", description="Image cachée", spoiler=True
    )
    carte = container(accent_color=0x57F287).add("## Galerie du jour").add(galerie)
    await ctx.respond(components=[carte])


@slash.command(description="Rapport en pièce jointe")
async def rapport(ctx):
    contenu = io.BytesIO("Rapport généré par le bot.\nTout fonctionne.\n".encode())
    fichier = discord.File(contenu, filename="rapport.txt")

    carte = (
        container(accent_color=0xFEE75C)
        .add("## Rapport quotidien")
        .add(separator())
        .file("rapport.txt")  # référence attachment://rapport.txt
    )
    await ctx.respond(components=[carte], files=[fichier])


client.run(os.environ["DISCORD_BOT_TOKEN"])
