import math
from odoo import models, fields
from odoo.orm.environments import UserError
from odoo.exceptions import UserError

class CalculateStaffingWizard(models.TransientModel):
    _name = "calculate.staffing.wizard"
    _description = "Calculate Staffing Wizard"

    partner_id = fields.Many2one(
        "res.partner",
        string="Customer",
        required=True
    )

    guests = fields.Integer(
        string="Number of Guests",
        required=True
    )

    duration = fields.Integer(
        string="Event Duration (Hours)",
        required=True
    )
    
    def action_generate(self):
        self.ensure_one()

        if self.guests <= 0:
            raise UserError("Number of Guests must be greater than 0.")

        if self.duration <= 0:
            raise UserError("Event Duration must be greater than 0.")

        waiters = math.ceil(self.guests / 20)
        bartenders = math.ceil(self.guests / 50)
        security = math.ceil(self.guests / 100)

        total_staff = waiters + bartenders + security
        
        try:
            waiter_product = self.env.ref(
                "event_staffing_sales.product_event_waiter"
            ).product_variant_id

            bartender_product = self.env.ref(
                "event_staffing_sales.product_event_bartender"
            ).product_variant_id

            security_product = self.env.ref(
                "event_staffing_sales.product_event_security"
            ).product_variant_id

            meal_product = self.env.ref(
                "event_staffing_sales.product_staff_meal_allowance"
            ).product_variant_id
        
        except ValueError:
            raise UserError("One or more required products are missing.")
        
        
        sale_order = self.env["sale.order"].create({
            "partner_id": self.partner_id.id,
        })
        
        self.env["sale.order.line"].create([
            {
                "order_id": sale_order.id,
                "product_id": waiter_product.id,
                "product_uom_qty": waiters,
                "price_unit": waiter_product.list_price,
            },
            {
                "order_id": sale_order.id,
                "product_id": bartender_product.id,
                "product_uom_qty": bartenders,
                "price_unit": bartender_product.list_price,
            },
            {
                "order_id": sale_order.id,
                "product_id": security_product.id,
                "product_uom_qty": security,
                "price_unit": security_product.list_price,
            },
        ])
        
        if self.duration > 4:
            self.env["sale.order.line"].create({
                "order_id": sale_order.id,
                "product_id": meal_product.id,
                "product_uom_qty": total_staff,
                "price_unit": meal_product.list_price,
            })
        
        return {
            "type": "ir.actions.act_window",
            "res_model": "sale.order",
            "res_id": sale_order.id,
            "view_mode": "form",
            "target": "current",
        }
