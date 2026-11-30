"""Mentions autorisées : contrôler qui reçoit réellement une notification.

/mentions membre role   montre trois façons d'écrire allowed_mentions.
"""

import os

import discord

from discord_interactions import send_message
from discord_interactions.slash import Role, SlashManager, User, guild_only, option

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)


@slash.command(description="Démo des mentions autorisées")
@option(User("membre", "Membre à mentionner"))
@option(Role("role", "Rôle à mentionner"))
@guild_only()
async def mentions(ctx, membre, role):
    texte = f"{membre.mention} {role.mention} @everyone"

    # 1. Style discord.js : seuls les utilisateurs sont notifiés
    await ctx.respond(f"[utilisateurs seulement] {texte}", allowed_mentions={"parse": ["users"]})

    # 2. Liste précise : uniquement ce rôle
    await send_message(ctx.channel, f"[ce rôle seulement] {texte}", allowed_mentions={"roles": [role]})

    # 3. Interrupteurs : personne n'est notifié
    await send_message(
        ctx.channel,
        f"[aucune notification] {texte}",
        allowed_mentions={"users": False, "roles": False, "everyone": False},
    )

    # discord.AllowedMentions est aussi accepté
    await send_message(ctx.channel, "Objet discord.py", allowed_mentions=discord.AllowedMentions.none())


client.run(os.environ["DISCORD_BOT_TOKEN"])
