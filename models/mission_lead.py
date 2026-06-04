from odoo import fields, models, api, _
from odoo.exceptions import ValidationError
from datetime import date
import random


class MissionLead(models.Model):
    _inherit = ['crm.lead']


    source = fields.Selection([
        ('platforme', 'Platforme'),
        ('compagnie', 'Compagnie'),
        ('expert', 'Expert'),
        ('bailleur', 'Bailleur'),
        ('direct', 'Direct'),
        ('autre', 'Autre'),
    ], string='Source')
    other_source = fields.Char(string='Autre Source')

    urgence = fields.Selection([
        ("oui","Oui"),
        ("non","Non")
    ], string='Urgence')

    date_of_mission = fields.Date(string="Date de Réception de la Mission" , default=fields.Date.today)
                # fields.Datetime(string='Date de Réception de la Mission', default=fields.Datetime.now)

    # var = random.randint(0, 9)
    ref_mission = fields.Char(string='Mission Reference', required=True, readonly=True,
                               default=lambda self: self.env['ir.sequence'].next_by_code('mission.lead'))

    sinister_nature = fields.Selection([
        ('environnement','Environnement'),
        ('sinister','Sinister')
	 ])
    sinister_type = fields.Selection([
        ('incendit','Incendit'),
        ('dde','DDE')
	 ])
    accident_type = fields.Selection([
        ('décontamination','Décontamination'),
        ('textile','Textile'),
        ('réhabilitation','Réhabilitation'),
        ('autre', 'Autre'),
	 ])
    dde_type = fields.Selection([
        ('désinfection','Désinfection'),
        ('assèchement','Assèchement'),
        ('rdf','RDF'),
        ('textile','Textile'),
        ('réhabilitation','Réhabilitation'),
        ('autre', 'Autre'),
	 ])
    env_type = fields.Selection([
        ('déplombage','Déplombage'),
        ('nettoyage','Nettoyage'),
        ('désinsectisation','Désinsectisation'),
        ('autre', 'Autre'),
	 ])
    project_manager = fields.Many2one(
        'res.users', string="Chargé d'affaires", default=lambda self: self.env.user,
        domain="['&', ('share', '=', False), ('company_ids', 'in', user_company_ids)]",
        check_company=True, index=True, tracking=True)
    quantity_surveyor = fields.Many2one(
        'res.partner', string='Métreur', check_company=True, index=True, tracking=10,
        domain="['|', ('company_id', '=', False), ('company_id', '=', company_id)]",
        help="Linked partner (optional). Usually created when converting the lead. You can find a partner by its Name, TIN, Email or Internal Reference.")
    file_manager = fields.Many2one(
        'res.users', string='Gestionnaire Dossier', default=lambda self: self.env.user,
        domain="['&', ('share', '=', False), ('company_ids', 'in', user_company_ids)]",
        check_company=True, index=True, tracking=True)

    address_worksite = fields.Char(string="Adresse Chantier ")
    building_info = fields.Char(string="batiment Informations")
    floor = fields.Char(string="Etage")
    access_codes = fields.Char(string="Codes d'Accès")
    comment = fields.Char(string="Commentaire")
    chantier_contact_name = fields.Char(string="Contact Nom")
    contact_function = fields.Char(string="Contact Fonction/Qualité")
    contact_phone = fields.Char(string="Contact Téléphone")
    contact_mail = fields.Char(string="Contact Mail")
    sinistre_nature = fields.Char(string="Nature du sinistre")
    sinistre_date = fields.Date(string="Date du sinistre")
    sinistre_ref = fields.Char(string="Référence du sinistre")
    franchise = fields.Selection([
        ("oui","Oui"),("non","Non")
	 ])
    franchise_montant = fields.Char(string="Montant du Franchise")
    tva = fields.Selection([
        ("oui","Oui"),("non","Non")
	 ])
    taux_tva = fields.Selection([
        ("10","10%"),("20","20%")
	 ])
    platforme_name = fields.Char(string="Nom de Platforme")
    platforme_ref = fields.Char(string="Référence de Platforme")
    compagnie_name = fields.Char(string="Nom de Compagnie")
    compagnie_ref = fields.Char(string="Référence de Compagnie")
    assurance_police = fields.Char(string="Police d'Assurance")
    cabinet_name = fields.Char(string="Nom de Cabinet")
    expert_name = fields.Char(string="Nom de l'Expert")
    expert_ref = fields.Char(string="Référence de l'Expert")
    expert_tel = fields.Char(string="Tel de l'Expert")
    expert_mail = fields.Char(string="Mail de l'Expert")
    cabinet_name_assure = fields.Char(string="Nom de Cabinet d'Assuré")
    expert_name_assure = fields.Char(string="Nom de l'Expert d'Assuré")
    expert_ref_assure = fields.Char(string="Référence de l'Expert d'Assuré")
    expert_tel_assure = fields.Char(string="Tel de l'Expert d'Assuré")
    expert_mail_assure = fields.Char(string="Mail de l'Expert d'Assuré")

    





    def action_send_notification(self):
        msg = "A New mission is assigned and ready to deal with"
        self.message_post(body=msg)





    def action_send_mail(self):

        body = _('Email sent to %s  <br/> email-message: %s <br/> date de la mission: %s <br/> source de la mission: %s <br/> montant du franchise: %s <br/> taux de tva: %s') % ((self.project_manager.name,self.quantity_surveyor.name,self.file_manager.name),"A New mission is assigned and ready to deal with. <br/> Mission Title => "+ self.name,self.date_of_mission, self.source, self.franchise_montant, self.taux_tva )

        mail_values = {
            'subject': "new Mission",
            'body_html': body,
            'email_from': "test@gmail.com",
            # 'email_to': [(4, partner.email) for partner in self.followers],
				'email_to':[self.project_manager.email,self.quantity_surveyor.email,self.file_manager.email],
				# 'email_cc':self.quantity_surveyor.email,
        }
        mail = self.env['mail.mail'].create(mail_values)
        mail.send()

        self.message_post(body=body)









