"""Tous les champs de modale : radio, cases à cocher, case unique et selects.

/inscription  ouvre un formulaire d'inscription à un événement.
Une modale accepte 5 composants : on en affiche deux variantes.
"""

import os

import discord

from discord_interactions import (
    ChannelTypes,
    InteractionRouter,
    ModalBuilder,
    container,
    respond_to_interaction,
    separator,
)
from discord_interactions.slash import SlashManager

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)
router = InteractionRouter()


@slash.command(description="S'inscrire à l'événement")
async def inscription(ctx):
    modale = (
        ModalBuilder("inscription", "Inscription à l'événement")
        .text("Remplis le formulaire, ça prend 30 secondes.")
        .radio(
            "creneau", "Créneau", [("Samedi matin", "sam_am"), ("Samedi soir", "sam_pm"), ("Dimanche", "dim")]
        )
        .checkboxes(
            "activites",
            "Activités",
            ["Tournoi", "Atelier", "Quiz", "Projection"],
            "Plusieurs choix possibles",
        )
        .user_select("equipe", "Coéquipiers", max_values=3, required=False)
        .checkbox("rappel", "Recevoir un rappel la veille", default=True)
    )
    await ctx.send_modal(modale)


@router.modal("inscription")
async def recu(interaction, valeurs):
    equipe = valeurs.users("equipe")
    activites = valeurs.get("activites", [])
    carte = (
        container(accent_color=0x57F287)
        .add("## Inscription confirmée ✅")
        .add(separator())
        .add(
            f"**Créneau** : `{valeurs['creneau']}`\n"
            f"**Activités** : {', '.join(activites) or 'aucune'}\n"
            f"**Équipe** : {', '.join(m.mention for m in equipe) or 'en solo'}\n"
            f"**Rappel** : {'oui' if valeurs['rappel'] else 'non'}"
        )
    )
    await respond_to_interaction(interaction, components=[carte], ephemeral=True)


@slash.command(description="Signaler un message à la modération")
async def signaler(ctx):
    modale = (
        ModalBuilder("signalement", "Signalement")
        .select("motif", "Motif", ["Spam", "Insulte", "Contenu choquant", "Autre"])
        .channel_select("salon", "Salon concerné", channel_types=ChannelTypes.TEXT_CHANNELS)
        .role_select("equipe_modo", "Équipe à prévenir", required=False)
        .paragraph("details", "Détails", required=False, max_length=500)
    )
    await ctx.send_modal(modale)


@router.modal("signalement")
async def signalement(interaction, valeurs):
    salon = valeurs.channels("salon")[0]
    await respond_to_interaction(
        interaction,
        f"Merci, signalement « {valeurs['motif'][0]} » dans <#{salon.id}> transmis.",
        ephemeral=True,
    )


@client.event
async def on_interaction(interaction: discord.Interaction):
    await router.handle(interaction)


client.run(os.environ["DISCORD_BOT_TOKEN"])
