from decimal import Decimal, InvalidOperation

from django import template

register = template.Library()


@register.filter
def inr(value) -> str:
    """Format a numeric value in Indian Rupees (e.g. ₹12,499.00 or ₹1,24,999.00)."""
    if value is None or value == '':
        return '₹0.00'
    try:
        amount = Decimal(str(value)).quantize(Decimal('0.01'))
    except (InvalidOperation, ValueError, TypeError):
        return f'₹{value}'

    sign = '-' if amount < 0 else ''
    amount = abs(amount)
    integer_part, decimal_part = f'{amount:.2f}'.split('.')

    if len(integer_part) <= 3:
        grouped = integer_part
    else:
        last_three = integer_part[-3:]
        rest = integer_part[:-3]
        pairs = []
        while len(rest) > 2:
            pairs.append(rest[-2:])
            rest = rest[:-2]
        if rest:
            pairs.append(rest)
        grouped = ','.join(reversed(pairs)) + ',' + last_three

    return f'{sign}₹{grouped}.{decimal_part}'
