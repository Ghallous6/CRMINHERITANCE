# CRM Inheritance Module - Odoo 17

Un module Odoo 17 spécialisé pour la **gestion des missions d'assurance sinistre** avec génération automatique de **PDFs de contrats** et **promesses d'embauche**.

## 📋 À Propos

Ce module étend le système CRM natif d'Odoo pour fournir une solution complète de gestion de missions d'assurance, incluant:

- ✅ Génération automatique de rapports PDF
- ✅ Gestion hiérarchique des sinistres (incendie, dégâts des eaux, environnement)
- ✅ Notifications automatiques par email
- ✅ Attribution de responsables (Chargé d'affaires, Métreur, Gestionnaire)
- ✅ Suivi détaillé des franchises et TVA
- ✅ Gestion des contacts (Experts, Compagnies, Cabinets)

## 🎯 Fonctionnalités Principales

### 1. **Modèle MissionLead**
Hérite de `crm.lead` et ajoute des champs spécifiques:

- **Référence Mission** - Numéro auto-généré
- **Source** - Plateforme, Compagnie, Expert, Bailleur, Direct, Autre
- **Type de Sinistre**
  - Environnement (Déplombage, Nettoyage, Désinsectisation)
  - Sinistre (Incendie, DDE)
  - Dégâts des Eaux (Désinfection, Assèchement, RDF, Textile)
- **Affectations** - Chargé d'affaires, Métreur, Gestionnaire Dossier
- **Détails du Chantier** - Adresse, Étage, Codes d'accès, Contact
- **Gestion Financière** - Franchise, Montant, TVA (10%, 20%)

### 2. **Rapport PDF - "Rapport de la Mission"**
- Format A4 Portrait
- En-têtes et pieds de page personnalisés
- Données formatées avec styles CSS
- Résolution 90 DPI

### 3. **Notifications Automatiques**
- **Notifications Internes** - Feed message Odoo
- **Emails** - Envoyés aux 3 responsables avec détails mission:
  - Titre
  - Date de mission
  - Source
  - Montant franchise
  - Taux TVA

### 4. **Interface Utilisateur**
Vue formulaire avec onglet "Details de la Mission" incluant:
- Groupe: Source de Mission
- Groupe: Date de Réception
- Groupe: Affectations avec boutons d'action
- Propriétés de lead avancées

## 📦 Installation

### Prérequis
- **Odoo 17.0** ou supérieur
- Accès aux paramètres de développement
- Module CRM activé

### Étapes d'Installation

1. **Cloner le repository**
```bash
cd ~/.local/share/Odoo/addons
git clone https://github.com/Ghallous6/CRMINHERITANCE.git crm_inheritance
```

2. **Redémarrer Odoo**
```bash
# Avec rechargement des modules
./odoo-bin --addons-path=~/.local/share/Odoo/addons -d votre_base_de_donnees -i crm_inheritance --stop-after-init
```

3. **Ou via l'interface Odoo**
   - Aller à **Apps**
   - Rechercher **crm inheritance**
   - Cliquer sur **Install**

## 🚀 Utilisation

### Créer une Nouvelle Mission

1. Accéder au module **CRM > Leads**
2. Créer un nouveau Lead
3. Dans l'onglet **"Details de la Mission"**:
   - Sélectionner la **Source** de mission
   - Choisir le **Type de Sinistre**
   - Affecter les responsables
   - Remplir les détails du chantier

### Générer un Rapport PDF

1. Ouvrir une mission (Lead)
2. Cliquer sur **Print > Rapport de la Mission**
3. Le PDF est généré automatiquement

### Envoyer des Notifications

1. Ouvrir une mission
2. **Send Notification** - Crée un message interne
3. **Send Mail** - Envoie un email aux responsables

## 📁 Structure du Projet

```
crm_inheritance/
├── __init__.py                 # Initialisation du module
├── __manifest__.py             # Configuration du module
├── controllers/
│   ├── __init__.py
│   └── controllers.py          # Contrôleurs (commenté)
├── models/
│   ├── __init__.py
│   └── mission_lead.py         # Modèle MissionLead
├── reports/
│   └── fiche_client.xml        # Template PDF du rapport
├── views/
│   └── mission_lead_view.xml   # Vue formulaire héritée
├── data/
│   └── data.xml                # Données initiales
├── demo/
│   └── demo.xml                # Données de démonstration
├── security/
│   └── ir.model.access.csv     # Contrôle d'accès
├── static/
│   └── src/img/                # Images et ressources
└── README.md                   # Ce fichier
```

## 🔧 Configuration

### Paramètres de Base
- **Séquence Mission** - Configurée dans `data/data.xml`
- **Format PDF** - A4 Portrait (configurable dans `fiche_client.xml`)
- **Email par défaut** - À modifier dans la méthode `action_send_mail()`

### Personnalisation
- **Templates PDF** - Éditer `reports/fiche_client.xml`
- **Champs additionnels** - Ajouter dans `models/mission_lead.py`
- **Styles** - Modifier CSS dans le template PDF

## 👥 Champs Principaux

| Champ | Type | Description |
|-------|------|-------------|
| `ref_mission` | Char | Référence auto-générée |
| `source` | Selection | Source de la mission |
| `date_of_mission` | Date | Date de réception |
| `project_manager` | Many2one | Chargé d'affaires |
| `quantity_surveyor` | Many2one | Métreur |
| `file_manager` | Many2one | Gestionnaire dossier |
| `sinister_nature` | Selection | Type de sinistre |
| `franchise` | Selection | Avec/Sans franchise |
| `taux_tva` | Selection | 10% ou 20% |

## 📧 Configuration Email

Modifier dans `models/mission_lead.py` la méthode `action_send_mail()`:

```python
mail_values = {
    'subject': "new Mission",
    'body_html': body,
    'email_from': "votre-email@example.com",  # À personnaliser
    'email_to': [self.project_manager.email, ...],
}
```

## 🔒 Sécurité

Le contrôle d'accès est configuré dans `security/ir.model.access.csv`. Modifier les permissions selon vos besoins.

## 📝 Licence

**AGPL-3** - GNU Affero General Public License v3

Ce module est open-source. Voir LICENSE pour plus de détails.

## 👨‍💻 Auteur

- **Haytam Ghallous** - Développeur

## 🐛 Signaler des Bugs

Pour signaler un bug ou proposer une amélioration:
1. Ouvrir une **Issue** sur GitHub
2. Décrire le problème en détail
3. Joindre des logs ou captures d'écran si applicable

## 📚 Documentation Odoo

- [Odoo 17 Documentation](https://www.odoo.com/documentation/17.0/)
- [Développement de Modules Odoo](https://www.odoo.com/documentation/17.0/developer.html)
- [QWeb Reports](https://www.odoo.com/documentation/17.0/developer/reference/backend/reports.html)

## 🙏 Remerciements

Basé sur les bonnes pratiques Odoo et la documentation officielle.

---

**Version:** 17.0.1.0.0  
**Dernière mise à jour:** Juin 2026  
**Repository:** https://github.com/Ghallous6/CRMINHERITANCE
