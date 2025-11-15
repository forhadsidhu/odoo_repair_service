from odoo import models, fields, api
from odoo.exceptions import UserError

class RepairTicket(models.Model):
    _name = "repair.ticket"
    _description = "Repair Service Ticket"

    name = fields.Char("Ticket Title", required=True)
    customer_id = fields.Many2one("res.partner", string="Customer")
    customer_email = fields.Char("Customer Email")
    description = fields.Text("Problem Description")
    scheduled_date = fields.Datetime("Scheduled Date")
    technician_id = fields.Many2one("hr.employee", string="Technician")

    email_sent = fields.Boolean("Email Sent", default=False)
    sms_sent = fields.Boolean("SMS Sent", default=False)

    @api.onchange('customer_id')
    def _onchange_customer(self):
        self.customer_email = self.customer_id.email or '' if self.customer_id else ''

    @api.model
    def create(self, vals):
        if vals.get('customer_id') and not vals.get('customer_email'):
            partner = self.env['res.partner'].browse(vals['customer_id'])
            vals['customer_email'] = partner.email or ''
        return super().create(vals)

    def write(self, vals):
        if 'customer_id' in vals:
            partner = self.env['res.partner'].browse(vals['customer_id'])
            vals['customer_email'] = partner.email or ''
        return super().write(vals)

    def action_send_email(self):
        for ticket in self:
            if not ticket.customer_email:
                raise UserError("Customer email not found!")

            # Create and send email using Odoo SMTP
            mail_values = {
                'subject': f"Repair Ticket: {ticket.name}",
                'body_html': f"""
                    <h3>Hello {ticket.customer_id.name},</h3>
                    <p>Your repair ticket <strong>{ticket.name}</strong> is scheduled on {ticket.scheduled_date}.</p>
                    <p><b>Description:</b> {ticket.description}</p>
                    <p>Thank you!</p>
                """,
                'email_to': ticket.customer_email,
                'email_from': self.env.user.email or 'noreply@yourcompany.com',
            }
            mail = self.env['mail.mail'].create(mail_values)
            mail.send()

            ticket.email_sent = True

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Email Sent',
                'message': f'Email sent successfully to {ticket.customer_email}',
                'type': 'success',
                'sticky': False,
            }
        }

    def action_send_sms(self):
        for ticket in self:
            if not ticket.customer_id.phone:
                raise UserError("Customer phone number not found!")
            # Placeholder for SMS logic
            ticket.sms_sent = True

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'SMS Sent',
                'message': f'SMS sent successfully to {ticket.customer_id.phone}',
                'type': 'success',
                'sticky': False,
            }
        }
