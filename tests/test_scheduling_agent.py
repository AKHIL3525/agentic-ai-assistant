from agents.scheduling_agent import (
    scheduling_agent
)

response = scheduling_agent(
    customer_name="Akhil",
    city="Mumbai",
    appointment_date="2026-07-10",
    appointment_time="11:00 AM"
)

print(response)