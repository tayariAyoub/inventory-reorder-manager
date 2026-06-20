"""Domain configuration for Inventory and Reorder Manager."""

TITLE = 'Inventory and Reorder Manager'
PROBLEM = 'Stockouts and over-ordering cost small businesses sales and cash.'
TARGET_CUSTOMERS = 'Retail stores, workshops, online sellers, and restaurant suppliers.'
FIELDS = {'sku': 'str', 'product': 'str', 'stock': 'float', 'reorder_level': 'float', 'unit_cost': 'float', 'supplier': 'str'}
DERIVED_FIELDS = [{'name': 'stock_value', 'op': 'multiply', 'fields': ['stock', 'unit_cost']}, {'name': 'reorder_quantity', 'op': 'positive_difference', 'fields': ['reorder_level', 'stock']}]
KPI_DEFINITIONS = [{'label': 'Stock value', 'op': 'sum', 'field': 'stock_value'}, {'label': 'Products', 'op': 'count'}, {'label': 'Units in stock', 'op': 'sum', 'field': 'stock'}]
ALERT_RULES = [{'field': 'stock', 'compare_field': 'reorder_level', 'op': 'lte_field', 'message': 'Reorder required'}]
SAMPLE_RECORDS = [{'sku': 'SKU-101', 'product': 'Coffee Beans 1kg', 'stock': 8, 'reorder_level': 12, 'unit_cost': 14.5, 'supplier': 'Roast GmbH'}, {'sku': 'SKU-102', 'product': 'Paper Cups', 'stock': 240, 'reorder_level': 100, 'unit_cost': 0.12, 'supplier': 'PackPro'}]
