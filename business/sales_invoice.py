import frappe
from erpnext.accounts.doctype.sales_invoice.sales_invoice import SalesInvoice
from pycoingecko import CoinGeckoAPI 
class SalesInvoiceCustom(SalesInvoice):
    """
        Inherit Core Sales Invoice & Extand It
    """
    def get_crypto_prices(self):
        """
            Get grand_total In BTC,ETH
        """
        cg=CoinGeckoAPI()
        price = frappe._dict(cg.get_price(ids=["bitcoin","ethereum"], vs_currencies=self.currency))
        print("GETTING PRICES, \n\n\n\n")
        return {
            'bitcoin':float(self.grand_total/price.bitcoin[self.currency.lower()]),
            'ethereum':float(self.grand_total/price.ethereum[self.currency.lower()])
            }


#-----------------------------------------Task Week 7--------------------------------------------
from erpnext.accounts.doctype.sales_invoice.sales_invoice import (
    make_delivery_note as core_make_delivery_note
)
@frappe.whitelist()
def make_delivery_note(source_name, target_doc=None):
    delivery_note = core_make_delivery_note(source_name, target_doc)
    if not delivery_note.get("special_note"):
        delivery_note.special_note = "Thank you for your business!"
    return delivery_note



# @frappe.whitelist()
# def make_delivery_note(source_name, target_doc=None):
#     """
#     Override core make_delivery_note
#     Set custom_special_note on Delivery Note if not already set
#     """

#     # Call core method
#     delivery_note = core_make_delivery_note(source_name, target_doc)

#     # Safety check
#     if not delivery_note or not delivery_note.name:
#         return delivery_note

#     # Set value only if empty
#     if not delivery_note.get("custom_special_note"):
#         delivery_note.db_set(
#             "custom_special_note",
#             "Thank you for your business!",
#             update_modified=False
#         )

#     return delivery_note
