# 2. Registro de migrantes: captura, revisión, aprobación y egreso

**Para:** todos los roles (cada sección dice quién la hace).

## 2.1 El recorrido de un registro

```text
 Voluntario / personal           No coordinador              Coordinador / admin
 ─────────────────────           ──────────────              ───────────────────
 Captura y envía  ──►  Pendiente de revisión  ──►  Pendiente de aprobación ──► Aprobado
                              │                           │
                              └─ Solicitar correcciones ◄─┘ Rechazar ──► Rechazado
                                        │
                     Quien capturó corrige y reenvía
```

| Estado | Significa |
|---|---|
| Borrador | Se está capturando; no ha entrado al flujo. |
| Pendiente de revisión | Esperando que un no coordinador lo revise. |
| Correcciones solicitadas | Regresó a quien lo capturó con comentarios. |
| Pendiente de aprobación | Revisado; espera la decisión de coordinación. |
| Aprobado | Es el registro oficial. Cuenta en estadísticas. |
| Rechazado | No se aceptó (queda el motivo). |

## 2.2 Capturar un registro nuevo (todos)

1. Menú **Espacio de migrantes → Registro de migrantes**.
2. Llena el cuestionario con la persona. Los campos siguen el formulario de la organización (fecha de atención, datos personales, país de origen, escolaridad, trayecto, destino…).
3. Revisa especialmente:
   - **Fecha de atención** (el día que llegó a Casa Monarca): se usa para estadísticas.
   - **Fecha en que ingresó a México**: debe ser anterior a la de atención.
4. Si el formulario permite adjuntar documentos de soporte, súbelos ahí.
5. Pulsa **Enviar registro**. Verás *"Registro enviado para revisión"*.

> Los voluntarios **no pueden volver a leer** el registro después de enviarlo: queda cifrado. Revisa todo antes de enviar.

## 2.3 Corregir un registro devuelto (quien lo capturó)

1. En el **Panel** aparece *"Registros de migrantes que requieren correcciones"*.
2. Lee el comentario de la persona revisora y pulsa **Corregir registro**.
3. Haz los cambios y pulsa **Reenviar registro**.

## 2.4 Revisar registros (no coordinador, coordinador, admin)

1. Menú **Revisión y aprobación**, sección *Registros pendientes de revisión*.
2. Abre cada registro y compáralo con la información de la persona.
   - Como **no coordinador** el contenido está cifrado: primero pide un **acceso temporal** (ver [manual 3](03-llaves-y-accesos-temporales.md)).
3. Decide:
   - **Enviar a aprobación**: escribe una nota opcional y toca tu llave de acceso.
   - **Solicitar correcciones**: las notas son **obligatorias**; explica qué falta o está mal.

## 2.5 Aprobar o rechazar (coordinador y admin)

1. Menú **Revisión y aprobación**, sección *Registros pendientes de aprobación final*.
2. Puedes filtrar por fecha en fila y por tipo: **Nuevos registros** o **Modificaciones**.
3. Por registro:
   - **Aprobar** → toca tu llave de acceso.
   - **Rechazar** → escribe el **motivo** y toca tu llave.
4. Aprobación masiva: marca **Seleccionar todos los filtrados**, revisa el número de seleccionados y aprueba con una sola llave.

> Al aprobar, el registro se vuelve a cifrar con la llave de "procesados". Ya no puede regresar a borrador.

## 2.6 Consultar y editar registros aprobados (no coordinador, coordinador, admin)

1. Menú **Registros actuales**: busca y filtra el directorio.
2. Para cambiar un registro aprobado (coordinador y admin) pulsa **Solicitar edición**.
3. Propón los cambios y pulsa **Enviar solicitud de edición**.
   - Los datos actuales siguen vigentes hasta que la modificación se apruebe.
   - La modificación aparece en aprobación final como **Modificación**.

## 2.7 Registrar la salida del albergue (coordinador y admin)

Un registro aprobado cuenta como **"en albergue"** hasta que se registra su egreso.

1. En **Registros actuales**, en la tarjeta de la persona, pulsa **Registrar egreso**.
2. Escribe la **Fecha de egreso** (no puede ser futura ni anterior a la fecha de atención).
3. Escribe **¿Por qué salió la persona?** (obligatorio). Ej.: *continuó su viaje hacia su destino final*.
4. Pulsa **Registrar egreso**.
5. Si fue un error, pulsa **Deshacer egreso**.

> El motivo se guarda cifrado y solo lo ven coordinación y administración. La bitácora guarda la fecha, nunca el texto del motivo.

## Problemas frecuentes

| Mensaje | Qué hacer |
|---|---|
| *"Sin departamento asignado"* | Pide a un administrador que te asigne departamento. |
| *"El registro cambió. Actualiza la lista"* | Alguien lo modificó al mismo tiempo. Pulsa **Actualizar** y repite. |
| *"Se canceló la aprobación con llave de acceso"* | No tocaste la llave a tiempo. Repite y tócala cuando parpadee. |
| Error 423 / *llaves bloqueadas* | Necesitas desbloquear tus llaves de lectura ([manual 3](03-llaves-y-accesos-temporales.md)). |
