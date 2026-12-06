"""Payroll simulation with configurable rates; not statutory payroll."""

from decimal import Decimal

def neto(bruto, deducciones):
    bruto=Decimal(str(bruto)); tasas=[Decimal(str(t)) for t in deducciones]
    if bruto<0 or any(t<0 for t in tasas) or sum(tasas)>1: raise ValueError('Datos inválidos')
    return (bruto*(1-sum(tasas))).quantize(Decimal('0.01'))
