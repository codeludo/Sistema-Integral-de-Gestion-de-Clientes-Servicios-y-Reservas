# Exercise: Software de Gestion (Software JF)

## Estructure

```markdown
SoftwareJF
├── models/
│   ├── BaseEntity
│   └── Customer   
├── services/
│   ├── RoomService
│   ├── EquipmentService
│   ├── AdvisoryService
│   └── Service    
├── exceptions/
│   └── error    
├── test/
└── main.py
```

## Rules

Customers can ask for one from three services:
- Room
- Equipment
- Specialized Advisory

Services have a hourly rate and a optional discount.

### Rooms

- Attendees are the expected number of people that will use the room.
Never allow a room to be booked with more people than the allowed.
- Rooms have a capacity and a location.
- Rooms can be booked for time periods greater than cero.

### Equipment

- Equipment is a service that can be rented for time periods from 1 hour onward.
- Any equipment has a fee of 5% from the total cost of the equipment for each hour booked.

### Specialized Advisory

- Specialized Advisory is a service that can be booked from 1 hour onward.
- Advisory overcharges are 10% of the total cost of the service when sessions extends beyond 4 hours.