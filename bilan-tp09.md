# TP09 - Bilan

## Mesures (etapes 6 et 7)

| Mesure | req/s | Mediane (ms) | p95 (ms) |
|---|---|---|---|
| Modele charge une seule fois | 32 | 27.5 | 54.2 |
| Modele recharge a chaque appel | 15 | 62.3 | 94.0 |
| 1 processus, 20 clients | 36 | 539.8 | 713.8 |
| 2 processus, 20 clients | 91 | 215.9 | 319.8 |

## Securite (etapes 9 a 16)

| Pratique | Attaque | Brouillon | Version securisee |
|---|---|---|---|
| HTTPS | Espion | Cle et donnees lisibles | Communication HTTPS reussie |
| Cle API | Dictionnaire | Cle trouvee apres 11 essais | 14 refus HTTP 401 |
| Secrets | Docker history | Cle visible | Cle absente de l'image |
| Validation | Entrees piegees | 3 HTTP 200 et 3 HTTP 500 | 6 HTTP 422 |
| Limite de debit | 100 requetes | 100 acceptees | 60 acceptees et 40 HTTP 429 |
| Erreurs discretes | montant = abc | HTTP 500 avec details avant correction | HTTP 422 sans details internes |
| Sans privileges | touch dans models/ | root : creation autorisee | app : Permission denied |
| Journal | Lecture des logs | Cle et donnees exposees | Identifiant, version, probabilite et duree |

