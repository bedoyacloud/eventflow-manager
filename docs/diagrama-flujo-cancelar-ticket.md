[Inicio]
   │
   ▼
[Un usuario ve "sus tickets" o el organizador ve los tickets de su evento]
   │
   ▼
[Pulsa "Cancelar" sobre un ticket]
   │
   ▼
¿Quien lo pide es el dueño del ticket, o un organizador/admin?
   ├─ No (es otro usuario cualquiera) → [Mensaje: "No puedes cancelar este ticket"] → [Fin]
   └─ Sí
        │
        ▼
     ¿El ticket ya estaba cancelado (active = False)?
        ├─ Sí → [Mensaje: "Este ticket ya estaba cancelado"] → [Fin]
        └─ No
             │
             ▼
        [Se actualiza el Ticket: active = False]
             │
             ▼
        [Las plazas libres del evento aumentan automáticamente,
         porque se calculan como: capacity − tickets activos]
             │
             ▼
        [Mensaje: "Ticket cancelado con éxito"]
             │
             ▼
           [Fin]
