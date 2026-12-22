"""Sonli javoblarni tekshirish uchun xavfsiz yordamchi funksiyalar.
Faqat son va birliklarni qabul qiladi; ifodalarni eval() bilan bajarmaydi.
"""
import re
from decimal import Decimal, InvalidOperation

UNIT_FACTORS = {
    "": ("dimensionless", Decimal("1")),
    "m": ("length", Decimal("1")), "cm": ("length", Decimal("0.01")),
    "mm": ("length", Decimal("0.001")), "km": ("length", Decimal("1000")),
    "s": ("time", Decimal("1")), "sek": ("time", Decimal("1")),
    "min": ("time", Decimal("60")), "h": ("time", Decimal("3600")),
    "kg": ("mass", Decimal("1")), "g": ("mass", Decimal("0.001")),
    "mg": ("mass", Decimal("0.000001")),
    "n": ("force", Decimal("1")), "kn": ("force", Decimal("1000")),
    "j": ("energy", Decimal("1")), "kj": ("energy", Decimal("1000")),
    "w": ("power", Decimal("1")), "kw": ("power", Decimal("1000")),
    "v": ("voltage", Decimal("1")), "mv": ("voltage", Decimal("0.001")),
    "a": ("current", Decimal("1")), "ma": ("current", Decimal("0.001")),
    "pa": ("pressure", Decimal("1")), "kpa": ("pressure", Decimal("1000")),
    "hz": ("frequency", Decimal("1")), "khz": ("frequency", Decimal("1000")),
    "m3": ("volume", Decimal("1")), "cm3": ("volume", Decimal("0.000001")),
    "l": ("volume", Decimal("0.001")), "ml": ("volume", Decimal("0.000001")),
    "kg/m3": ("density", Decimal("1")), "g/cm3": ("density", Decimal("1000")),
}
PATTERN = re.compile(r"^\s*([+-]?(?:\d+(?:[.,]\d*)?|[.,]\d+)(?:[eE][+-]?\d+)?)\s*([A-Za-z0-9/³]*)\s*$")

def parse_quantity(value):
    if isinstance(value, (int, float, Decimal)):
        return Decimal(str(value)), "dimensionless"
    match = PATTERN.match(str(value).replace("³", "3").replace(" ", ""))
    if not match:
        raise ValueError("Javob son va ixtiyoriy birlikdan iborat bo‘lishi kerak.")
    try:
        number = Decimal(match.group(1).replace(",", "."))
    except InvalidOperation as exc:
        raise ValueError("Son formati noto‘g‘ri.") from exc
    unit = match.group(2).lower()
    if unit not in UNIT_FACTORS:
        raise ValueError("Bu birlik hali tekshiruvchi lug‘atida yo‘q.")
    dimension, factor = UNIT_FACTORS[unit]
    return number * factor, dimension

def check_numeric_answer(student_answer, expected_answer, tolerance=Decimal("0.01")):
    """Natija: (correct: bool, message: str)."""
    try:
        actual, actual_dim = parse_quantity(student_answer)
        expected, expected_dim = parse_quantity(expected_answer)
    except (ValueError, InvalidOperation) as exc:
        return False, str(exc)
    if actual_dim != expected_dim:
        return False, "O‘lchov birligi yoki fizik kattalik turi mos emas."
    if abs(expected) == 0:
        ok = abs(actual) <= tolerance
    else:
        ok = abs(actual - expected) <= abs(expected) * tolerance
    return ok, ("To‘g‘ri javob." if ok else "Javob noto‘g‘ri. Hisoblash bosqichlari va birliklarni qayta tekshiring.")
