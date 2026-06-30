from services.technician_service import (
    get_available_technicians
)

from services.appointment_service import (
    create_appointment
)


def scheduling_agent(
    customer_name,
    city,
    appointment_date,
    appointment_time
):

    technicians = (
        get_available_technicians(city)
    )

    if not technicians:

        return (
            f"No technicians are currently "
            f"available in {city}."
        )

    technician = technicians[0]

    appointment = (
        create_appointment(
            customer_name,
            technician["technician_name"],
            city,
            appointment_date,
            appointment_time
        )
    )

    return f"""
Appointment Booked Successfully

Customer:
{customer_name}

Technician:
{technician['technician_name']}

City:
{city}

Date:
{appointment_date}

Time:
{appointment_time}
"""