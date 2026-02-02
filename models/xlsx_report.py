from odoo import http
from odoo.http import request
import io
import xlsxwriter


class XlsxReport(http.Controller):

    @http.route('/excel/report', type='http', auth='user')
    def excel_report(self, wizard_id=None, **kwargs):

        if not wizard_id:
            return request.not_found()

        wizard = request.env['tax.member.wizard'].browse(int(wizard_id)).sudo()
        if not wizard.exists():
            return request.not_found()

        date_from = wizard.date_from
        date_to = wizard.date_to
        partner_id = wizard.staff_member.name or ''

        domain = [
            ('invoice_date', '>=', date_from),
            ('invoice_date', '<=', date_to),
            ('staff_member', '=', partner_id),
            ('move_type', 'in', ['out_invoice', 'out_refund']),
            ('state', '=', 'posted'),
        ]
        invoices = request.env['account.move'].sudo().search(domain)

        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {'in_memory': True})
        sheet = workbook.add_worksheet('Tax Report')

        header = workbook.add_format({'bold': True, 'bg_color': '#D4D4D4', 'border': 1, 'align': 'center'})
        cell = workbook.add_format({'border': 1, 'align': 'center'})
        sheet.set_column(0, 2, 20)
        sheet.set_column(1, 0, 20)
        sheet.set_column(1, 1, 20)
        sheet.set_column(2, 2, 20)

        staff_name = wizard.staff_member.display_name or wizard.staff_member.name or ''
        sheet.merge_range(0, 0, 0, 2, staff_name, header)
        sheet.write(1, 0, 'Invoice', header)
        sheet.write(1, 1, 'Untaxed', header)
        sheet.write(1, 2, 'Collected', header)
        total_untaxed = 0
        total_collected = 0

        row = 2
        for inv in invoices:
            sign = -1 if inv.move_type == 'out_refund' else 1
            collected = (inv.amount_total - inv.amount_residual) * sign
            untaxed = inv.amount_untaxed * sign
            total_collected += collected
            total_untaxed += untaxed

            sheet.write(row, 0, inv.name or '', cell)
            sheet.write(row, 1, untaxed, cell)
            sheet.write(row, 2, collected, cell)

            row += 1

            sheet.write(row, 0, 'Total', header)
            sheet.write(row, 1, total_untaxed, header)
            sheet.write(row, 2, total_collected, header)

        workbook.close()
        output.seek(0)

        file_name = 'report.xlsx'
        return request.make_response(
            output.getvalue(),
            headers=[
                ('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'),
                ('Content-Disposition', f'attachment; filename={file_name}'),
            ]
        )
