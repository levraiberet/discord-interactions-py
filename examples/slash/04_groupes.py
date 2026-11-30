"""Groupes et sous-groupes de commandes.

/config voir
/config definir cle valeur
/config reinitialiser
/config salons bienvenue salon
/config salons logs salon
"""

import os

import discord

from discord_interactions import ChannelTypes, container, separator
from discord_interactions.slash import (
    Channel,
    SlashManager,
    String,
    guild_only,
    has_permissions,
    option,
)

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)

reglages = {}  # id serveur -> dict

config = slash.group("config", "Configuration du bot")
salons = config.subgroup("salons", "Salons utilisés par le bot")


def du_serveur(ctx) -> dict:
    return reglages.setdefault(ctx.guild_id, {"prefixe": "!", "langue": "fr"})


@config.command(description="Voir la configuration")
@guild_only()
async def voir(ctx):
    lignes = "\n".join(f"**{cle}** : `{valeur}`" for cle, valeur in du_serveur(ctx).items())
    await ctx.respond(
        components=[container(accent_color=0x5865F2).add("## Configuration").add(separator()).add(lignes)]
    )


@config.command(description="Modifier une valeur")
@option(String("cle", "Réglage", choices=[("Préfixe", "prefixe"), ("Langue", "langue")]))
@option(String("valeur", "Nouvelle valeur", max_length=20))
@has_permissions(manage_guild=True)
async def definir(ctx, cle, valeur):
    du_serveur(ctx)[cle] = valeur
    await ctx.respond(f"✅ **{cle}** = `{valeur}`", ephemeral=True)


@config.command(description="Revenir aux valeurs par défaut")
@has_permissions(manage_guild=True)
async def reinitialiser(ctx):
    reglages.pop(ctx.guild_id, None)
    await ctx.respond("Configuration réinitialisée.", ephemeral=True)


@salons.command(description="Salon de bienvenue")
@option(Channel("salon", "Salon", channel_types=ChannelTypes.TEXT_CHANNELS))
@has_permissions(manage_guild=True)
async def bienvenue(ctx, salon):
    du_serveur(ctx)["bienvenue"] = salon.id
    await ctx.respond(f"Salon de bienvenue : {salon.mention}", ephemeral=True)


@salons.command(description="Salon des logs")
@option(Channel("salon", "Salon", channel_types=ChannelTypes.TEXT_CHANNELS))
@has_permissions(manage_guild=True)
async def logs(ctx, salon):
    du_serveur(ctx)["logs"] = salon.id
    await ctx.respond(f"Salon des logs : {salon.mention}", ephemeral=True)


client.run(os.environ["DISCORD_BOT_TOKEN"])
