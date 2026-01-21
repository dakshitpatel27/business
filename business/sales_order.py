
#-----------------------------------------Task Week 7--------------------------------------------

import frappe
def before_save(doc, method):
    """
        Calculate Total
    """
    if doc.docstatus != 0:
        return

    base_amount = doc.total
    doc.custom_discount_percentage = 5
    discount_amt = ((base_amount * 5) / 100)
    doc.discount_amount = discount_amt

    doc.grand_total=doc.total-discount_amt
    doc.custom_discount_amount=discount_amt
    doc.rounded_total=doc.grand_total+doc.rounding_adjustment
    doc.net_total=doc.rounded_total

    doc.in_words = frappe.utils.money_in_words(doc.grand_total, doc.currency)
    doc.base_in_words = frappe.utils.money_in_words(
        doc.base_grand_total, doc.company_currency
    )