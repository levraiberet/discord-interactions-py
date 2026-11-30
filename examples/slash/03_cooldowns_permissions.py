"""Cooldowns et permissions.

/travail            1 fois toutes les 30 s par membre
/annonce texte      réservé à « Gérer les messages », 1 fois par minute par serveur
/solde, /payer      cooldown partagé entre deux commandes
/arret              propriétaire du bot uniquement (détecté automatiquement)
/boost              durée de cooldown dynamique
"""

import os
import random

import discord

from discord_interactions.slash import (
    CommandOnCooldown,
    DynamicCooldown,
    Integer,
    SharedCooldown,
    SlashManager,
    String,
    User,
    cooldown,
    default_permissions,
    guild_cooldown,
    guild_only,
    has_permissions,
    option,
    owner_only,
)

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)

soldes = {}  # id membre -> pièces
economie = SharedCooldown("economie", rate=3, per=60)


@slash.command(description="Travailler pour gagner des pièces")
@cooldown(1, 30)
async def travail(ctx):
    gain = random.randint(10, 50)
    soldes[ctx.user.id] = soldes.get(ctx.user.id, 0) + gain
    await ctx.respond(f"Tu as gagné **{gain}** pièces 💰")


@slash.command(description="Publier une annonce")
@option(String("texte", "Contenu de l'annonce", max_length=1500))
@guild_only()
@default_permissions(manage_messages=True)  # masque la commande aux autres membres
@has_permissions(manage_messages=True)  # et vérifie quand même à l'exécution
@guild_cooldown(1, 60)
async def annonce(ctx, texte):
    await ctx.respond(f"📢 {texte}")


@slash.command(description="Voir ton solde")
@economie.apply
async def solde(ctx):
    await ctx.respond(f"Solde : **{soldes.get(ctx.user.id, 0)}** pièces", ephemeral=True)


@slash.command(description="Payer un membre")
@option(User("membre", "Destinataire", allow_bots=False))
@option(Integer("montant", "Montant", min_value=1))
@economie.apply
async def payer(ctx, membre, montant):
    if soldes.get(ctx.user.id, 0) < montant:
        await ctx.respond("Solde insuffisant.", ephemeral=True)
        return
    soldes[ctx.user.id] -= montant
    soldes[membre.id] = soldes.get(membre.id, 0) + montant
    await ctx.respond(f"{ctx.user.mention} a payé **{montant}** pièces à {membre.mention}")


@slash.command(description="Arrêter le bot")
@owner_only()
async def arret(ctx):
    await ctx.respond("Arrêt…", ephemeral=True)
    await client.close()


def duree_boost(interaction: discord.Interaction) -> float:
    """Les boosters du serveur attendent 5 s, les autres 30 s."""
    return 5.0 if getattr(interaction.user, "premium_since", None) else 30.0


@slash.command(description="Commande avec cooldown dynamique")
@DynamicCooldown(rate=1, per_func=duree_boost)
async def boost(ctx):
    await ctx.respond("Action effectuée ⚡")


@slash.on_error
async def erreurs(ctx, error):
    if isinstance(error, CommandOnCooldown):
        await ctx.respond(f"⏳ Patiente encore **{error.retry_after:.0f} s**.", ephemeral=True)
        return True
    return False  # laisse la gestion par défaut traiter les autres erreurs


client.run(os.environ["DISCORD_BOT_TOKEN"])
