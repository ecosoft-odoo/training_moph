# Copyright 2023 Ecosoft Co., Ltd. (http://ecosoft.co.th)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Training - Form",
    "version": "18.0.1.0.0",
    "author": "Ecosoft",
    "category": "Training",
    "license": "AGPL-3",
    "depends": ["sale"],
    "data": [
        "data/paperformat_data.xml",
        "reports/quotation_form.xml",
        "reports/sale_report.xml",
    ],
    "assets": {
        "web.report_assets_common": [
            "training/static/scss/style_report.scss",
        ],
    },
    "installable": True,
}
