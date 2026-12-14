# MVP de EventFlow Manager

## Usuarios
Hay dos tipos de perfil, pero ambos son un `User` de Django (no hay tablas de usuario separadas):

- **Organizador**: un usuario marcado como staff/superusuario en Django. Crea eventos.
- **Usuario registrado**: cualquier persona que se registra. Compra tickets.

Además hay un tercer caso que no requiere cuenta:

- **Visitante anónimo**: cualquiera que entra a la web sin iniciar sesión.

## Qué puede ver un visitante anónimo (sin registrarse)
- La lista de eventos disponibles.
- El detalle de un evento: título, descripción, fechas, lugar (site), precio y shows asociados.

No puede comprar tickets ni ver tickets de nadie. Para eso Django redirige al login (`@login_required`), como explica el notebook 09.

## Qué puede hacer un usuario registrado
- Todo lo del visitante anónimo.
- Comprar un ticket para un evento, si quedan plazas disponibles.
- Ver sus propios tickets.
- Cancelar su propio ticket (pasa a `active = False`).

## Qué puede hacer el organizador
- Todo lo del usuario registrado.
- Crear eventos (título, descripción, fechas, plazas, precio, lugar y shows).
- Crear sites y shows.
- Ver, desde el panel de administración, qué tickets se han vendido para sus eventos.

El rol de organizador no es una tabla nueva: se usa el sistema de permisos de Django (es o no `staff`), como se explica en el notebook 09.

## Modelo de datos
- **Profile**: amplía el `User` de Django con el teléfono (relación 1:1).
- **Site**: el lugar donde se celebra un evento (relación 1:N con Event).
- **Event**: el evento en sí, con sus plazas (`capacity`) y precio. Tiene un `site` y un `organizer`.
- **Show**: una actuación o parte del evento. Relación N:M con Event, mediante la tabla `Event_Shows`.
- **Ticket**: la reserva de un usuario para un evento. Guarda cantidad, si está activo, si está pagado, el precio total y la fecha de creación.

## Qué queda fuera de esta versión (y por qué)
- **Lista de espera**: se decidió retirarla para mantener el modelo simple (decisión del 9 de diciembre).
- **Pagos reales**: `pay` es un campo booleano que marca el organizador a mano; no hay pasarela de pago.
- **Varios organizadores por evento**: cada evento tiene un único organizador.
- **Notificaciones por email**: no se envían avisos al comprar o cancelar un ticket.

Estas quedan como posibles mejoras futuras, mencionadas en la sección de conclusiones de la memoria.
