# Modelo relacional de EventFlow Manager

Este modelo fue propuesto por el profesor en clase (9 y 14 de diciembre). Aquí explico cada tabla y por qué cada relación es del tipo que es.

## Las 5 tablas

```
PROFILE:
- telephone: string
- user_id: ref(user)

SITE:
- id: uuid
- name: string

EVENT:
- id: uuid
- title: string
- description: string
- start_date: datetime
- end_date: datetime
- capacity: integer
- price: decimal
- site: ref(site)
- organizer: ref(user)

SHOW:
- id: uuid
- title: string
- description: string

EVENT_SHOWS:
- event_id: ref(event)
- show_id: ref(show)

TICKET:
- id: uuid
- quantity: integer
- active: boolean
- pay: boolean
- total_price: decimal
- created_at: datetime
- event_id: ref(event)
- user_id: ref(user)
```

## Por qué cada relación es de ese tipo

### Profile ↔ User → 1:1
A cada usuario le corresponde un único Profile, con un único teléfono. No tiene sentido que un mismo usuario tenga dos Profile con dos teléfonos distintos. En Django se escribe con `OneToOneField`.

### Site ↔ Event → 1:N
Un mismo site (por ejemplo, un teatro) puede acoger muchos eventos distintos a lo largo del tiempo. En cambio, un evento concreto solo se celebra en un sitio. Por eso la clave foránea `site` va en `Event` (el lado "muchos"), no al revés. Se escribe con `ForeignKey`.

### User (organizer) ↔ Event → 1:N
Un usuario marcado como organizador puede crear varios eventos distintos, pero cada evento concreto tiene un único organizador (el usuario que lo creó). La clave foránea `organizer` va en `Event`, igual que con `site`. También es `ForeignKey`.

### Event ↔ Show → N:M
Un evento puede tener varios shows (por ejemplo, un festival con varias actuaciones), y el modelo del profesor permite que el mismo show pueda aparecer en más de un evento. En mi proyecto, en la práctica, cada show pertenece solo a su evento, pero mantengo la relación N:M tal como la definió el profesor: así el modelo queda preparado por si en el futuro un mismo show se repitiera en varios eventos, sin tener que rediseñar nada. Como esta tabla intermedia (`EVENT_SHOWS`) no guarda ningún dato propio, en Django basta con `shows = models.ManyToManyField(Show)` dentro de `Event`, y Django crea la tabla intermedia por su cuenta.

### User ↔ Event mediante Ticket → N:M, con datos propios
Un mismo evento puede tener muchos tickets (de usuarios distintos), y un mismo usuario puede tener tickets de varios eventos distintos. Es, en el fondo, la misma estructura que `EVENT_SHOWS` (une un lado con el otro), pero con una diferencia clave: `Ticket` sí guarda información propia de cada compra (`quantity`, `active`, `pay`, `total_price`, `created_at`), que no cabría en una tabla intermedia automática. Por eso Ticket se escribe a mano como un modelo propio, con dos `ForeignKey` (a `User` y a `Event`) más esos campos adicionales.

## Regla general que aprendí
- Relación N:M **sin** datos propios → `ManyToManyField` (Django crea la tabla intermedia solo).
- Relación N:M **con** datos propios → hay que escribir el modelo intermedio a mano, con dos `ForeignKey`.

### Notas adicionales
Profile no repite los datos del usuario: el email, el nombre y la contraseña ya están en el User de Django. Profile solo añade lo que falta, como el teléfono.
