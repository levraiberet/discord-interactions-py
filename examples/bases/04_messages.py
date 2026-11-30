"""Messages : réponse, réponse différée, followup, édition, salon et message privé.

/messages  montre toutes les façons d'envoyer et de modifier un message.
"""

import asyncio
import os

import discord

from discord_interactions import edit_message, send_message
from discord_interactions.slash import SlashManager

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)


@slash.command(description="Tour d'horizon de l'envoi de messages")
async def messages(ctx):
    # 1. Réponse différée : « réfléchit… » pendant un traitement long
    await ctx.defer(ephemeral=True)
    await asyncio.sleep(1)

    # 2. Après un defer, respond() envoie automatiquement un followup
    await ctx.respond("Traitement terminé ✅")

    # 3. Édition de la réponse d'origine
    await ctx.edit("Traitement terminé ✅ (message modifié)")

    # 4. Message dans le salon, sans interaction
    message = await send_message(ctx.channel, "Message envoyé directement dans le salon.")

    # 5. Réponse à ce message, puis édition
    await send_message(ctx.channel, "Je réponds au message précédent.", reply_to=message)
    await edit_message(message, "Message envoyé directement dans le salon (modifié).")

    # 6. Message privé : un membre ou un utilisateur fonctionne comme destination
    try:
        await send_message(ctx.user, "Coucou en message privé 📬")
    except discord.Forbidden:
        await ctx.respond("Tes messages privés sont fermés.", ephemeral=True)


client.run(os.environ["DISCORD_BOT_TOKEN"])
