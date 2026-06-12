import unittest
from miniproject import show_devices,calculate_energy_financials

empty_list = []
def test_empty_devices_list():
    show_devices(empty_list) == False

discount_list = [

    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 120000, 'new_index': 180000, 'status': 'Normal'},

    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}

]

def test_financials_with_discount():
    calculate_energy_financials(discount_list) == (66200,3,64214)

non_discount_list = [

    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},

    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}

]
def test_financials_no_discount():
    calculate_energy_financials(non_discount_list) == (9500,0,9500)