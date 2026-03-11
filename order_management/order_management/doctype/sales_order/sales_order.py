# Copyright (c) 2026, shrikant and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe import _


class SalesOrder(Document):
	def validate(self):
		if len(self.sales_order_item)<=0:
			frappe.throw(_("Please select at least one item"))
   
		for each in self.sales_order_item:
			item_stock = frappe.db.get_value("Item",{"item_name":each.item},['stock_quantity'])
			if item_stock <= 0 :
				frappe.throw(f"{each.item} is out of stock")
	
	def on_update(self):
		pass