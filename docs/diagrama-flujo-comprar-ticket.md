[Inicio]
   │
   ▼
[El usuario (registrado o no) navega la lista de eventos]
   │
   ▼
[Entra al detalle de un evento que le interesa]
   │
   ▼
[Pulsa "Comprar ticket"]
   │
   ▼
¿Está registrado / ha iniciado sesión?
   ├─ No → [Se le redirige a registro / login] → (al terminar, vuelve al evento)
   └─ Sí
        │
        ▼
     ¿Quedan plazas disponibles? (capacity − tickets activos)
        ├─ No → [Mensaje: "Este evento está agotado (Sold Out)"] → [Fin]
        └─ Sí
             │
             ▼
        [El sistema le pide la cantidad de entradas]
             │
             ▼
        [El sistema calcula total_price = cantidad × precio del evento]
             │
             ▼
        [Se le muestra un resumen: evento, fecha, cantidad y precio total]
             │
             ▼
        [Se crea el Ticket: active=True, pay=False, created_at=ahora]
             │
             ▼
        [Mensaje: "Ticket comprado con éxito"]
             │
             ▼
           [Fin]
