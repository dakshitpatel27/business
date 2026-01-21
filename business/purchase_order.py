
#-----------------------------------------Task Week 7--------------------------------------------


import frappe
from erpnext.buying.doctype.purchase_order.purchase_order import PurchaseOrder

class CustomPurchaseOrder(PurchaseOrder):

    def validate(self):
        super().validate()
        self.validate_expected_delivery_date()

    def validate_expected_delivery_date(self):
        if not self.expected_delivery_date:
            frappe.throw("Expected Delivery Date is mandatory before saving Purchase Order.")
