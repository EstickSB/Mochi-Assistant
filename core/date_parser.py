from datetime import datetime
import calendar

MONTHS_ES = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4,
    "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
    "septiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12
}

def parse_month_to_range(month_name: str, year: int = None) -> tuple:
    """
    Given a month name in Spanish, returns a tuple (start_date, end_date) 
    in YYYY-MM-DD format.
    """
    if year is None:
        year = datetime.now().year
        
    month = MONTHS_ES.get(month_name.lower().strip())
    if not month:
        return ("", "")
        
    last_day = calendar.monthrange(year, month)[1]
    
    start_date = f"{year}-{month:02d}-01"
    end_date = f"{year}-{month:02d}-{last_day:02d}"
    
    return (start_date, end_date)

def get_year_range(year: int = None) -> tuple:
    if year is None:
        year = datetime.now().year
    return (f"{year}-01-01", f"{year}-12-31")
