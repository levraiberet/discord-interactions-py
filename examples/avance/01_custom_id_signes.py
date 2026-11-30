"""custom_id signés : données infalsifiables et expiration intégrée.

Un custom_id classique peut être recréé par un client modifié. Avec une
signature HMAC, le bot vérifie que les données viennent bien de lui.

/acheter   propose un achat dont le prix est signé et expire en 60 s.
"""

import os

import discord

from discord_interactions import (
    create_action_row,
    create_signed_button,
    parse_signed_custom_id,
    respond_to_interaction,
)
from discord_interactions.slash import SlashManager

SECRET = os.environ.get("BUTTON_SECRET", "change-moi")

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)


@slash.command(description="Acheter un objet")
async def acheter(ctx):
    bouton = create_signed_button(
        "achat",
        SECRET,
        data={"objet": "épée", "prix": 150, "acheteur": ctx.user.id},
        ttl_seconds=60,
        label="Acheter l'épée (150 pièces)",
        style="success",
    )
    await ctx.respond("Boutique :", components=[create_action_row(bouton)])


@client.event
async def on_interaction(interaction: discord.Interaction):
    custom_id = (interaction.data or {}).get("custom_id", "")
    if interaction.type is not discord.InteractionType.component or not custom_id.startswith("achat:"):
        return

    _, data, valide, raison = parse_signed_custom_id(custom_id, SECRET)
    if not valide:
        messages = {"expired": "Offre expirée ⌛", "bad_signature": "Bouton falsifié 🚫"}
        await respond_to_interaction(interaction, messages.get(raison, "Bouton invalide."), ephemeral=True)
        return
    if data["acheteur"] != interaction.user.id:
        await respond_to_interaction(interaction, "Cette offre ne t'est pas destinée.", ephemeral=True)
        return
    await respond_to_interaction(
        interaction, f"Achat de **{data['objet']}** pour {data['prix']} pièces ✅", ephemeral=True
    )


client.run(os.environ["DISCORD_BOT_TOKEN"])
