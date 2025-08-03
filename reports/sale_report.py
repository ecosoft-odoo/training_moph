# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.tools import SQL


class SaleAnalysisReport(models.Model):
    _name = "sale.analysis.report"
    _description = "Sale Ananlysis Report"
    _auto = False

    partner_id = fields.Many2one(
        "res.partner",
        string="Customer",
    )
    product_id = fields.Many2one(
        "product.product",
        string="Product",
    )
    product_uom_qty = fields.Float(
        string="QTY",
    )
    price_unit = fields.Float(
        string="Unit Price",
    )
    price_subtotal = fields.Float(
        string="Price Subtotal",
    )


    @property
    def _table_query(self) -> SQL:
        return SQL("%s %s %s", self._select(), self._from(), self._where())

    @api.model
    def _select(self) -> SQL:
        return SQL(
            '''
            select so_line.id, so_line.product_id, so.partner_id, so_line.product_uom_qty, so_line.price_unit, so_line.price_subtotal
            '''
        )

    @api.model
    def _from(self) -> SQL:
        return SQL(
            '''
            from sale_order so
            left join sale_order_line so_line on so.id = so_line.order_id
            '''
        )

    @api.model
    def _where(self) -> SQL:
        return SQL(
            '''
            where so.state = 'sale'
            '''
        )