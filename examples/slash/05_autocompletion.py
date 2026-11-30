"""Autocomplétion : liste fixe, dictionnaire et fonction asynchrone.

/pays nom          liste fixe filtrée pendant la frappe
/fuseau zone       libellés lisibles, valeurs techniques
/recherche terme   suggestions calculées à la volée (selon les autres options)
"""

import os

import discord

from discord_interactions.slash import (
    AutocompleteContext,
    SlashManager,
    String,
    filter_choices,
    from_dict,
    from_list,
    option,
)

client = discord.Client(intents=discord.Intents.default())
slash = SlashManager(client)

PAYS = [
    "France",
    "Belgique",
    "Suisse",
    "Canada",
    "Luxembourg",
    "Maroc",
    "Sénégal",
    "Côte d'Ivoire",
    "Tunisie",
]
FUSEAUX = {
    "Paris (UTC+1)": "Europe/Paris",
    "Montréal (UTC−5)": "America/Montreal",
    "Dakar (UTC)": "Africa/Dakar",
}
ARTICLES = {
    "python": ["Bien démarrer", "Les décorateurs", "asyncio en pratique", "Typage statique"],
    "discord": ["Composants V2", "Modales modernes", "Commandes slash", "Permissions"],
}


@slash.command(description="Choisir un pays")
@option(String("nom", "Pays", autocomplete=from_list(PAYS)))
async def pays(ctx, nom):
    await ctx.respond(f"Pays choisi : **{nom}**")


@slash.command(description="Choisir un fuseau horaire")
@option(String("zone", "Fuseau horaire", autocomplete=from_dict(FUSEAUX)))
async def fuseau(ctx, zone):
    await ctx.respond(f"Fuseau enregistré : `{zone}`")


async def suggerer_articles(ctx: AutocompleteContext):
    """ctx.value : saisie en cours ; ctx.options : options déjà remplies."""
    sujet = ctx.options.get("sujet") or "python"
    titres = ARTICLES.get(sujet, [])
    return filter_choices([(t, t) for t in titres], ctx.value, fuzzy=True)


@slash.command(description="Rechercher un article")
@option(String("sujet", "Sujet", choices=[("Python", "python"), ("Discord", "discord")]))
@option(String("terme", "Article", autocomplete=suggerer_articles))
async def recherche(ctx, sujet, terme):
    await ctx.respond(f"📄 **{terme}** ({sujet})")


client.run(os.environ["DISCORD_BOT_TOKEN"])
