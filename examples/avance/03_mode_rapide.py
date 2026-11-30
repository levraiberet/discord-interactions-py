"""Mode rapide : un sondage complet en quelques lignes.

/sondage question choix1 choix2 [choix3]
Les votes sont gardés en mémoire ; chaque clic met à jour les compteurs.
"""

import os

import discord

from discord_interactions import (
    InteractionRouter,
    quick_button,
    quick_container,
    respond_to_interaction,
    update_message,
)
from discord_interactions.slash import SlashManager, String, option

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)
router = InteractionRouter()

sondages = {}  # id interaction -> {"question": str, "choix": [...], "votes": {user_id: index}}


def carte(sondage_id: int) -> dict:
    sondage = sondages[sondage_id]
    totaux = [0] * len(sondage["choix"])
    for index in sondage["votes"].values():
        totaux[index] += 1
    return quick_container(
        title=f"📊 {sondage['question']}",
        lines=[f"**{choix}** — {n} vote(s)" for choix, n in zip(sondage["choix"], totaux)],
        color=0x5865F2,
        buttons=[
            quick_button("vote", choix, style="secondary", data={"s": sondage_id, "i": i})
            for i, choix in enumerate(sondage["choix"])
        ],
    )


@slash.command(description="Créer un sondage")
@option(String("question", "Question", max_length=200))
@option(String("choix1", "Premier choix", max_length=40))
@option(String("choix2", "Deuxième choix", max_length=40))
@option(String("choix3", "Troisième choix", max_length=40, required=False))
async def sondage(ctx, question, choix1, choix2, choix3):
    sondage_id = ctx.interaction.id
    sondages[sondage_id] = {
        "question": question,
        "choix": [c for c in (choix1, choix2, choix3) if c],
        "votes": {},
    }
    await ctx.respond(components=[carte(sondage_id)])


@router.on("vote")
async def voter(interaction, data):
    sondage = sondages.get(data["s"])
    if sondage is None:
        await respond_to_interaction(interaction, "Ce sondage n'existe plus.", ephemeral=True)
        return
    sondage["votes"][interaction.user.id] = data["i"]
    await update_message(interaction, components=[carte(data["s"])])


@client.event
async def on_interaction(interaction: discord.Interaction):
    await router.handle(interaction)


client.run(os.environ["DISCORD_BOT_TOKEN"])
