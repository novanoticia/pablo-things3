<!-- i18n idioma=fr fuente=SKILL.md fuente-sha256=086b16676336 estado=borrador-ia -->

# Things 3 : textes en français

Commence chaque réponse par : **Traduction générée automatiquement, non révisée par une personne.**

## Textes fixes

| ID | es | fr |
|---|---|---|
| `formulario` | Para crear la tarea en Things 3 necesito estos datos: | Pour créer la tâche dans Things 3, j’ai besoin de ces informations : |
| `titulo` | **Título** (obligatorio): | **Titre** (obligatoire) : |
| `notas` | **Notas** (opcional): | **Notes** (facultatif) : |
| `inicio` | **Fecha de inicio** (opcional, ej: "mañana", "el lunes", "en 2 semanas"): | **Date de début** (facultatif, p. ex. « demain », « lundi », « dans 2 semaines ») : |
| `plazo` | **Fecha límite / deadline** (opcional): | **Échéance** (facultatif) : |
| `etiquetas` | **Etiquetas** (opcional, separadas por comas): | **Mots-clés** (facultatif, séparés par des virgules) : |
| `destino` | **Área o Proyecto** (opcional — si no indicas nada, va al Inbox): | **Domaine ou projet** (facultatif — sans indication, la tâche va dans « À classer ») : |
| `sin_notas` | (sin notas) | (sans notes) |
| `atrasadas` | atrasadas | en retard ou déjà commencées |
| `hoy` | hoy | aujourd’hui |
| `futuras` | futuras | à venir |
| `sin_fecha` | sin_fecha | sans date |

## Règles

- `SKILL.md` reste la source de chaque étape. Si ce fichier le contredit, `SKILL.md` prévaut.
- Demande une confirmation explicite avant de marquer une tâche comme terminée, même s’il n’y a qu’une candidate : « Est-ce que je marque cette tâche comme terminée ? », avec son titre, son ID et son lien.
- N’affirme qu’une tâche est créée ou terminée qu’après l’avoir vérifié dans Things. Si tu fournis un script, précise qu’il n’a pas été exécuté.
- Pour les exports, donne toujours la date d’export, la source et l’ancienneté des données. Signale un export de plus de 24 heures et précise qu’il s’agit d’un instantané, pas d’une synchronisation en direct.
- Une date de début n’est pas une échéance. Quand une date de début passée place une tâche dans `atrasadas`, dis « date de début dépassée », pas « échéance dépassée ».
- Écris les dates avec le mois en lettres (3 avril 2027).
- `sin_notas` ne sert que dans la réponse : ne le modifie pas dans l’AppleScript.
- Garde tels quels : l’AppleScript, les commandes, les options et leurs valeurs (`--grupo atrasadas`), les clés et valeurs JSON, les ID, les liens, l’objet du message `Things 3 | Programadas` et le dossier `Programadas de Things`.
- `consultar_exportacion.py` signale ses erreurs en espagnol : cite le message et explique-le en français.
- Les exports n’ont été vérifiés qu’en espagnol. Si le script en rejette un venant d’un appareil dans une autre langue, dis-le et ne devine pas son contenu.

---

Élaboré avec l’assistance de l’IA ; nécessite une révision humaine.
