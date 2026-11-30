# Exemples

Chaque fichier est un bot complet et autonome, centré sur un seul sujet.

```bash
pip install levraiberet-discord-interactions
DISCORD_BOT_TOKEN=ton_token python examples/bases/01_bot_minimal.py
```

Variable facultative : `DISCORD_GUILD_ID` (exemples qui la lisent) synchronise les commandes sur un seul serveur, ce qui est instantané pendant les tests.

> Chaque exemple remplace l'ensemble des commandes slash du bot au démarrage. Utilise un bot de test.

## Bases

| Fichier | Sujet |
| --- | --- |
| [01_bot_minimal.py](bases/01_bot_minimal.py) | Une commande, un bouton, une mise à jour |
| [02_boutons.py](bases/02_boutons.py) | Styles, emojis, liens, données dans le `custom_id` |
| [03_selects.py](bases/03_selects.py) | Selects texte, utilisateurs, rôles, salons et lecture des valeurs |
| [04_messages.py](bases/04_messages.py) | Defer, followup, édition, salon, réponse, message privé |

## Composants V2

| Fichier | Sujet |
| --- | --- |
| [01_containers.py](composants_v2/01_containers.py) | Container, sections, miniature, séparateurs |
| [02_medias_fichiers.py](composants_v2/02_medias_fichiers.py) | Galerie, spoiler, fichier joint |
| [03_mise_a_jour.py](composants_v2/03_mise_a_jour.py) | `row_update`, `update_component`, `remove_component` |
| [04_pagination.py](composants_v2/04_pagination.py) | Pagination sans état |
| [05_expiration.py](composants_v2/05_expiration.py) | Désactivation automatique des boutons |

## Modales

| Fichier | Sujet |
| --- | --- |
| [01_modale_simple.py](modales/01_modale_simple.py) | `ModalBuilder` et routage de la soumission |
| [02_tous_les_champs.py](modales/02_tous_les_champs.py) | Radio, cases à cocher, selects d'entités |
| [03_envoi_fichiers.py](modales/03_envoi_fichiers.py) | FileUpload et republication dans une galerie |

## Commandes slash

| Fichier | Sujet |
| --- | --- |
| [01_bases.py](slash/01_bases.py) | Déclaration, réponse, éphémère |
| [02_options.py](slash/02_options.py) | Choix, bornes, regex, objets résolus, pièces jointes |
| [03_cooldowns_permissions.py](slash/03_cooldowns_permissions.py) | Cooldowns simples, partagés, dynamiques et permissions |
| [04_groupes.py](slash/04_groupes.py) | Groupes et sous-groupes |
| [05_autocompletion.py](slash/05_autocompletion.py) | Autocomplétion fixe et dynamique |
| [06_installation_utilisateur.py](slash/06_installation_utilisateur.py) | Commandes utilisables partout |
| [07_middlewares.py](slash/07_middlewares.py) | Journalisation, maintenance, anti-spam |

## Avancé

| Fichier | Sujet |
| --- | --- |
| [01_custom_id_signes.py](avance/01_custom_id_signes.py) | `custom_id` signés HMAC avec expiration |
| [02_mentions.py](avance/02_mentions.py) | Mentions autorisées |
| [03_mode_rapide.py](avance/03_mode_rapide.py) | Sondage complet en quelques lignes |
