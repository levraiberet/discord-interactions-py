"""Middlewares : journalisation, mode maintenance et anti-spam global.

Les middlewares s'exécutent avant et après chaque commande, dans l'ordre
de leur priorité (la plus basse d'abord).
"""

import logging
import os

import discord

from discord_interactions.slash import (
    SlashManager,
    logging_middleware,
    maintenance_middleware,
    ratelimit_middleware,
)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s : %(message)s")

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)

etat = {"maintenance": False}
PROPRIETAIRE = int(os.getenv("OWNER_ID", "0"))

slash.add_middleware(logging_middleware())
slash.add_middleware(ratelimit_middleware(max_commands_per_minute=20))
slash.add_middleware(
    maintenance_middleware(is_enabled=lambda: etat["maintenance"], allowed_users=[PROPRIETAIRE])
)


@slash.middleware("bloquer_nuit")
async def bloquer_nuit(ctx):
    """Un middleware « before » : renvoyer False annule la commande."""
    if ctx.command_name == "dormir":
        await ctx.respond("Chut, tout le monde dort 😴", ephemeral=True)
        return False
    return True


@slash.middleware("chrono")
async def apres(ctx, result, error):
    """Un middleware « after » : reçoit le résultat ou l'erreur."""
    if error:
        logging.getLogger("bot").warning("/%s a échoué : %s", ctx.command_name, error)


@slash.command(description="Basculer le mode maintenance")
async def maintenance(ctx):
    if ctx.user.id != PROPRIETAIRE:
        await ctx.respond("Réservé au propriétaire.", ephemeral=True)
        return
    etat["maintenance"] = not etat["maintenance"]
    await ctx.respond(
        f"Maintenance : **{'activée' if etat['maintenance'] else 'désactivée'}**", ephemeral=True
    )


@slash.command(description="Commande toujours bloquée par un middleware")
async def dormir(ctx):
    await ctx.respond("Jamais affiché.")


@slash.command(description="Lever une erreur volontairement")
async def plantage(ctx):
    raise RuntimeError("erreur de démonstration")


client.run(os.environ["DISCORD_BOT_TOKEN"])
