from datetime import timedelta
from models import Ticket, SlaCalendar
from extensions import db

def reduce_sla_by_date_range(start_date, end_date):
    current = start_date
    reduce_days = 0
    skipped = []

    while current <= end_date:
        if SlaCalendar.query.filter_by(date=current).first():
            skipped.append(current)
        else:
            reduce_days += 1
        current += timedelta(days=1)

    tickets = Ticket.query.filter(
        Ticket.sla > 0,
        Ticket.status_ticket != '4'
    ).all()

    for ticket in tickets:
        ticket.sla = max(ticket.sla - reduce_days, 0)

    db.session.commit()

    print("-----")
    print(f"SLA dikurangi : {reduce_days}")
    print(f"Hari di-skip  : {skipped}")
