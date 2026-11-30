"""Menus de sélection : texte, utilisateurs, rôles et salons.

/selects  envoie quatre menus ; chaque choix est lu avec parse_values(),
          qui renvoie des objets discord.py (Member, Role, salon) résolus.
"""

import os

import discord

from discord_interactions import (
    ChannelTypes,
    InteractionRouter,
    create_action_row,
    create_channel_select_menu,
    create_role_select_menu,
    create_select_menu,
    create_user_select_menu,
    parse_values,
    respond_to_interaction,
    select_option,
)
from discord_interactions.slash import SlashManager

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)
router = InteractionRouter()


@slash.command(description="Démo des menus de sélection")
async def selects(ctx):
    langages = create_select_menu(
        "langage",
        placeholder="Ton langage préféré",
        options=[
            select_option("Python", "py", "Lisible et polyvalent", emoji="🐍"),
            select_option("Rust", "rs", "Rapide et sûr", emoji="🦀"),
            select_option("JavaScript", "js", "Partout sur le web", emoji="🟨"),
        ],
    )
    await ctx.respond(
        "Fais tes choix :",
        components=[
            create_action_row(langages),
            create_action_row(create_user_select_menu("membres", "Choisis des membres", max_values=3)),
            create_action_row(create_role_select_menu("roles", "Choisis un rôle")),
            create_action_row(
                create_channel_select_menu(
                    "salon", "Choisis un salon", channel_types=ChannelTypes.TEXT_CHANNELS
                )
            ),
        ],
    )


@router.select("langage")
async def langage(interaction):
    choix = parse_values(interaction)["langage"]
    await respond_to_interaction(interaction, f"Langage choisi : `{choix[0]}`", ephemeral=True)


@router.select("membres")
async def membres(interaction):
    membres = parse_values(interaction).users("membres")
    noms = ", ".join(m.mention for m in membres)
    await respond_to_interaction(interaction, f"Membres : {noms}", ephemeral=True)


@router.select("roles")
async def roles(interaction):
    role = parse_values(interaction).roles("roles")[0]
    await respond_to_interaction(interaction, f"Rôle : {role.mention}", ephemeral=True)


@router.select("salon")
async def salon(interaction):
    salon = parse_values(interaction).channels("salon")[0]
    await respond_to_interaction(interaction, f"Salon : <#{salon.id}>", ephemeral=True)


@client.event
async def on_interaction(interaction: discord.Interaction):
    await router.handle(interaction)


client.run(os.environ["DISCORD_BOT_TOKEN"])
