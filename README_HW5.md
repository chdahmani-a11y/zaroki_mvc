## Design Patterns - Partie 5 (Builder + Factory)

Dans cette partie du projet, nous appliquons deux patrons de conception (Design Patterns) de type Création utilisés pour améliorer la modularité et la flexibilité de notre application MVC :

Builder Pattern : pour construire un objet Member étape par étape, de manière claire et configurable.

Factory Pattern : pour créer dynamiquement un système de stockage (CSV ou JSON) sans modifier le reste du programme.



##Comment exécuter?
Ouvrir un terminal dans le projet zaroki_mvc

Lancer la démo :python demos/demo_builder_factory.py
Deux fichiers seront générés automatiquement :
data/demo_members.csv
data/demo_members.json

Ils contiennent le même membre, mais créés et sauvegardés via Builder + Factory.
-----------------------------------------------------------
Pourquoi utiliser ces patterns ?

Ils rendent le code plus modulaire et réutilisable.

Le projet devient extensible : on pourra ajouter un stockage en base de données plus tard sans toucher au reste du code.

Ils facilitent les tests et réduisent les dépendances.

Le Builder améliore la lisibilité et réduit les erreurs de construction d’objet.