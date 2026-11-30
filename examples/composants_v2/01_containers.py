"""Containers V2 : texte, séparateurs, sections et boutons dans une carte.

/carte  envoie une carte de profil.
Le flag IS_COMPONENTS_V2 est ajouté automatiquement dès qu'un composant V2 est présent.
"""

import os

import discord

from discord_interactions import container, create_button, section, separator
from discord_interactions.slash import SlashManager

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)


@slash.command(description="Carte de profil en composants V2")
async def carte(ctx):
    user = ctx.user
    carte = (
        container(accent_color=0x5865F2)
        .add(
            section(f"# {user.display_name}", f"Membre depuis le {user.created_at:%d/%m/%Y}").thumbnail(
                user.display_avatar.url, "Avatar"
            )
        )
        .add(separator())
        .add("**Niveau** 12 · **XP** 3 450 / 5 000")
        .add(separator(divider=False, spacing="large"))
        .add(section("Envie de changer de pseudo ?").button(create_button("pseudo", "Modifier", emoji="✏️")))
        .row(
            create_button("stats", "Statistiques", style="secondary"),
            create_button("badges", "Badges", style="secondary"),
        )
    )
    # Avec des composants V2, un texte passé en content devient un TextDisplay en tête.
    await ctx.respond(components=[carte])


client.run(os.environ["DISCORD_BOT_TOKEN"])
