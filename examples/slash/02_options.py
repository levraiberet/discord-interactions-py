"""Options typées : choix, bornes, regex, objets résolus et pièces jointes.

/calcul a b operation        nombres bornés + choix
/profil membre [visible]     le membre arrive en objet discord.Member, pas en ID
/couleur hex                 validation par expression régulière
/avatar image                pièce jointe filtrée côté Discord (images seulement)
"""

import os

import discord

from discord_interactions import container, section, separator
from discord_interactions.slash import (
    Attachment,
    Boolean,
    Integer,
    Number,
    SlashManager,
    String,
    User,
    option,
)

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)

OPERATIONS = {
    "add": ("+", lambda a, b: a + b),
    "sub": ("−", lambda a, b: a - b),
    "mul": ("×", lambda a, b: a * b),
    "div": ("÷", lambda a, b: a / b),
}


@slash.command(description="Calculatrice")
@option(Number("a", "Premier nombre", min_value=-1e6, max_value=1e6, precision=2))
@option(Number("b", "Second nombre", min_value=-1e6, max_value=1e6, precision=2))
@option(
    String(
        "operation",
        "Opération",
        choices=[
            ("Addition", "add"),
            ("Soustraction", "sub"),
            ("Multiplication", "mul"),
            ("Division", "div"),
        ],
    )
)
async def calcul(ctx, a, b, operation):
    if operation == "div" and b == 0:
        await ctx.respond("Division par zéro impossible.", ephemeral=True)
        return
    symbole, fonction = OPERATIONS[operation]
    await ctx.respond(f"`{a} {symbole} {b} = {round(fonction(a, b), 4)}`")


@slash.command(description="Profil d'un membre")
@option(User("membre", "Membre à afficher", allow_bots=False))
@option(Boolean("visible", "Visible par tout le monde ?", required=False, default=False))
async def profil(ctx, membre, visible):
    couleur = getattr(membre, "color", None)
    carte = (
        container(accent_color=couleur.value if couleur and couleur.value else 0x2ECC71)
        .add(
            section(f"## {membre.display_name}", f"**ID** : `{membre.id}`").thumbnail(
                membre.display_avatar.url
            )
        )
        .add(separator())
        .add(f"**Compte créé le** : {membre.created_at:%d/%m/%Y}")
    )
    await ctx.respond(components=[carte], ephemeral=not visible)


@slash.command(description="Aperçu d'une couleur")
@option(
    String(
        "hex",
        "Code couleur (#RRGGBB)",
        pattern=r"^#[0-9A-Fa-f]{6}$",
        pattern_error="Format attendu : #RRGGBB, par exemple #FF5733",
    )
)
async def couleur(ctx, hex):
    await ctx.respond(components=[container(accent_color=int(hex[1:], 16)).add(f"## {hex.upper()}")])


@slash.command(description="Afficher une image")
@option(Attachment("image", "Une image (8 Mo max)", file_types=["image"], max_size=8 * 1024 * 1024))
async def avatar(ctx, image):
    await ctx.respond(components=[container().add(f"**{image.filename}**").gallery(image.url)])


@slash.command(description="Répéter un message")
@option(String("texte", "Texte à répéter", max_length=200))
@option(Integer("fois", "Nombre de répétitions", required=False, default=1, min_value=1, max_value=5))
async def repeter(ctx, texte, fois):
    await ctx.respond("\n".join([texte] * fois))


client.run(os.environ["DISCORD_BOT_TOKEN"])
