from odoo import models, fields, api

class RealEstate(models.Model):
    _name = 'real.estate'
    _description = 'Real Estate Property'
    
    name = fields.Char(string="Property Name", required=True)
    location = fields.Char(string="Location")
    property_type_id = fields.Many2one('real.estate.property.type', string="Property Type")
    price = fields.Float(string="Price")
    area = fields.Float(string="Area")
    bedrooms = fields.Integer(string="Bedrooms", default=1)
    bathrooms = fields.Integer(string="Bathrooms", default=1)
    salesperson_id = fields.Many2one('res.users', string="Salesperson", default=lambda self: self.env.user)
    buyer_id = fields.Many2one('res.partner', string="Buyer")
    state = fields.Selection([
        ('new', 'New'),
        ('offer_received', 'Offer Received'),
        ('offer_accepted', 'Offer Accepted'),
        ('sold', 'Sold'),
        ('canceled', 'Canceled'),
        ('deleted', 'Deleted')  
    ], string="Status", default='new')
    date_availability = fields.Date(string="Available From", default=fields.Date.today)
    date_sold = fields.Date(string="Sold On")
    description = fields.Text(string="Description")
    has_garage = fields.Boolean(string="Has Garage")
    living_area = fields.Float(string="Living Area (sqm)")
    garden_area = fields.Float(string="Garden Area (sqm)", default=0.0)
    total_area = fields.Float(string="Total Area (sqm)", compute="_compute_total_area", store=True)
    expected_price = fields.Float(string="Expected Price")
    selling_price = fields.Float(string="Selling Price")
    best_offer = fields.Float(string="Best Offer", compute="_compute_best_offer", store=True)
    
    # إضافة حقل الصورة
    image = fields.Binary(string="Property Image")

    @api.depends('living_area', 'garden_area')
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area

    @api.depends('selling_price')
    def _compute_best_offer(self):
        for record in self:
            record.best_offer = record.selling_price if record.selling_price else 0.0

    def action_sold(self):
        for record in self:
            record.state = 'sold'
            record.date_sold = fields.Date.today()

    def action_unsold(self):
        for record in self:
            record.state = 'new'
            record.date_sold = False

    def action_cancel(self):
        for record in self:
            record.state = 'canceled'

    def action_delete(self):
        for record in self:
            record.state = 'deleted'  
