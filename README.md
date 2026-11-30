# discord-interactions-py

Exemples de [`levraiberet-discord-interactions`](https://pypi.org/project/levraiberet-discord-interactions/) : composants V2, modales modernes et commandes slash pour **discord.py**, en appels directs à l'API Discord.

```bash
pip install levraiberet-discord-interactions
```

Site et documentation complète (français et anglais) : **https://discordpy.levraiberet.ovh**

## Lancer un exemple

```bash
DISCORD_BOT_TOKEN=ton_token python examples/bases/01_bot_minimal.py
```

Chaque fichier est un bot autonome centré sur un seul sujet. La liste complète est dans [`examples/`](examples/).

| Dossier | Contenu |
| --- | --- |
| [`bases/`](examples/bases/) | Bot minimal, boutons, menus de sélection, envoi de messages |
| [`composants_v2/`](examples/composants_v2/) | Containers, médias et fichiers, mise à jour, pagination, expiration |
| [`modales/`](examples/modales/) | Modale simple, tous les champs, envoi de fichiers |
| [`slash/`](examples/slash/) | Options, cooldowns, permissions, groupes, autocomplétion, installation utilisateur, middlewares |
| [`avance/`](examples/avance/) | custom_id signés, mentions autorisées, mode rapide |

> Chaque exemple remplace les commandes slash du bot au démarrage : utilise un bot de test.

## Licence

MIT
