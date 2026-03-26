# Projet Architecture Logicielle : Système de Gestion F1 (Micro-kernel)

## 🏎️ Contexte du Projet
L'objectif est de concevoir un noyau logiciel (Kernel) capable de piloter une saison de Formule 1. Le système doit être hautement extensible pour permettre aux écuries et aux organisateurs d'ajouter de nouveaux éléments (circuits, pièces, types de courses) sans modifier le code central.

L'architecture choisie est la **Micro-kernel Architecture** (ou Plug-in Architecture).

---

## 🛠️ Spécifications du Noyau (Core)
Le "Châssis" logiciel doit :
1. **Gérer le cycle de vie des plugins** : Détection, chargement et déchargement dynamique.
2. **Exposer une API/Interface** : Permettre aux plugins de communiquer avec le système central.
3. **Indépendance** : Le noyau ne doit posséder aucune connaissance de l'implémentation interne des plugins à la compilation.

---

## 🧩 Les Plugins à implémenter

Votre système doit supporter les quatre types de plugins suivants :

### 1. `GrandPrixPlugin` (Gestion de Course)
Ce plugin permet de décrire un week-end de course standard.
* **Structure** : Une zone de course composée d'une liste de **Secteurs** (S1, S2, S3) contenant des défis techniques ou des virages spécifiques.
* **Défis** : Chaque secteur impacte l'usure des pneus et la consommation de carburant.
* **Condition de fin** : Un Grand Prix contient au minimum un **Arrêt aux stands stratégique**. Il se termine obligatoirement par le franchissement du **Drapeau à damier**.

### 2. `EnduranceRacePlugin` (Mode Spécial)
Ce plugin décrit des épreuves de type "24h du Mans" ou courses de très longue durée.
* **Spécificités** : Les zones sont beaucoup plus vastes et le nombre de tours est largement supérieur.
* **Difficulté** : Les probabilités de pannes mécaniques sont accrues. Les dégâts subis par les composants sont plus importants que dans un Grand Prix classique.
* **Récompense** : Permet de débloquer des composants techniques de prestige (Tier supérieur).

### 3. `TechnicalPackagePlugin` (Équipement de la Monoplace)
Ce plugin définit l'ensemble des composants aérodynamiques et mécaniques installés sur la voiture. Un "Set" de composants comprend les éléments suivants (tous facultatifs) :
* **Aérodynamisme** : Aileron Avant, Aileron Arrière (DRS), Pontons, Fond Plat.
* **Mécanique** : Unité de Puissance (Moteur), Suspensions Avant/Arrière, Système de Freinage.
* **Sécurité & Liaison au sol** : Halo, Pneumatiques (Tendres, Mediums, Durs).
* **Accessoires** : Volant multifonction, Caméra embarquée.

### 4. `SeasonCalendarPlugin` (Structure Mondiale)
Ce plugin permet de structurer la hiérarchie géographique de la compétition.
* **Continent** : Représente une zone mondiale (ex: Europe, Asie, Moyen-Orient).
* **Région/Pays** : Un continent est composé de plusieurs pays organisateurs.
* **Circuit** : Chaque pays contient une liste de circuits homologués pour la saison.

---

## 📋 Contraintes Techniques
* **Langage** : Python
* **Dynamic Loading** : Les plugins doivent être chargés via un dossier `/plugins` sans recompilation du noyau.
* **Design Pattern** : Utilisation stricte du pattern Micro-kernel.
* **Interface** : Chaque type de plugin doit implémenter une interface commune définie par le Core.