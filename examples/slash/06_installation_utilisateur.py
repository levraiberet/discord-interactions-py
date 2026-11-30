"""Commandes installables par l'utilisateur : utilisables partout, même hors serveur.

/note texte   disponible en serveur, en message privé avec le bot et dans les groupes.
/dm-seulement uniquement en message privé avec le bot.

Il faut aussi activer « User Install » dans le portail développeur (Installation).
"""

import os

import discord

from discord_interactions.slash import (
    IntegrationType,
    InteractionContext,
    SlashManager,
    String,
    contexts,
    integration_types,
    option,
    user_installable,
)

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)

notes = {}  # id utilisateur -> liste de notes


@slash.command(description="Garder une note privée", ephemeral=True)
@option(String("texte", "Contenu de la note", max_length=300))
@user_installable()
async def note(ctx, texte):
    notes.setdefault(ctx.user.id, []).append(texte)
    await ctx.respond(f"Note enregistrée ({len(notes[ctx.user.id])} au total).")


@slash.command(name="dm-seulement", description="Commande réservée aux messages privés")
@integration_types(IntegrationType.GUILD_INSTALL, IntegrationType.USER_INSTALL)
@contexts(InteractionContext.BOT_DM)
async def dm_seulement(ctx):
    await ctx.respond("On est bien en message privé 🔒")


client.run(os.environ["DISCORD_BOT_TOKEN"])
