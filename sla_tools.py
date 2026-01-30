from datetime import timedelta, date
from app import db
from models import Ticket, SlaCalendar

def force_reduce_sla_with_calendar(start_date, end_date):
    current = start_date
    reduce_days = 0

    while current <= end_date:
        if not SlaCalendar.query.filter_by(date=current).first():
            reduce_days += 1
        current += timedelta(days=1)

    tickets = Ticket.query.filter(
        Ticket.sla > 0,
        Ticket.status_ticket != '4'
    ).all()

    for t in tickets:
        t.sla = max(t.sla - reduce_days, 0)

    db.session.commit()

    print(f"SLA dikurangi {reduce_days} hari (calendar aware)")