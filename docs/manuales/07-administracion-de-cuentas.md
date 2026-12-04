# 7. Administración: invitaciones, cuentas, departamentos y bitácora

**Para:** coordinadores (invitaciones) y administradores (todo).

## 7.1 Invitar a una persona (coordinador y admin)

Una invitación pasa por cuatro pasos. Están separados a propósito: así nadie crea cuentas con solo saber un correo.

```text
Borrador ──► Verificada (por teléfono o en persona) ──► Enlace emitido ──► Canjeada
                         └──────────── Revocar en cualquier momento ────────────┘
```

1. Menú **Invitaciones**.
2. Escribe el **Correo de destino** y elige el **Rol**. Pulsa **Crear borrador de invitación**.
3. **Confirma la identidad** de la persona fuera del sistema: llámala o atiéndela en persona.
   - Elige el **Método de verificación** (*Teléfono* o *En persona*).
   - Escribe una **Nota de verificación** opcional (por ejemplo, "Llamada al número del expediente de RH").
   - Pulsa **Registrar verificación**.
4. Elige la **Duración del enlace emitido** (1 a 48 horas) y pulsa **Emitir enlace de registro**.
5. Pulsa **Copiar enlace** y envíalo a la persona por un medio privado.
6. Si se equivocaron de correo o la persona ya no se integra, pulsa **Revocar invitación**.

> La opción *Administrador (temporal solo en desarrollo)* solo aparece con `TEMPORARY_DEV_ADMIN_INVITES=true`. En producción esa variable va en `false` y no se invitan administradores por esta vía.

## 7.2 Gestión de cuentas (solo admin)

Menú **Panel de administración → Gestión de cuentas**. Ahí ves a cada usuario con su rol, estado de inscripción (TOTP y llave de acceso) y último inicio de sesión.

Todas estas acciones piden **tocar tu llave de acceso** y permiten escribir un **motivo de auditoría**:

| Acción | Cuándo |
|---|---|
| **Cambiar rol** | Ascensos o cambios de función. Solo entre coordinador, no coordinador y voluntario. Para ascender a **coordinador**, la persona debe tener ya una llave de acceso registrada. |
| **Restablecer la inscripción TOTP** | La persona perdió o cambió de celular. |
| **Revocar todas las llaves de acceso** | Perdió su YubiKey o se la robaron. |
| **Emitir un enlace para restablecer contraseña** | Olvidó la contraseña. |
| **Suspender / reactivar** | Baja temporal o definitiva. **No se borran cuentas**: el historial, las firmas y la bitácora siguen ligados a la persona. |

Después de una recuperación, la persona tendrá que volver a inscribir el factor en su siguiente acceso.

> Las cuentas de administrador no se pueden modificar desde aquí; eso se hará con un flujo reforzado en el futuro.

## 7.3 Departamentos

Cada cambio en el sistema exige un departamento. Una persona sin departamento no puede guardar cambios.

- **Desde la web:** en *Gestión de cuentas*, edita los departamentos del usuario.
- **Desde la terminal del servidor** (TI):

  ```bash
  php artisan users:departments persona@ejemplo.org                         # ver
  php artisan users:departments persona@ejemplo.org information_technology  # agregar
  php artisan users:departments persona@ejemplo.org legal --replace         # reemplazar todos
  ```

## 7.4 Bitácora (solo admin)

Menú **Bitácora**. Registra todo en modo **solo anexar**: nadie puede editar ni borrar eventos.

1. Busca por evento, persona, recurso o IP.
2. Filtra por **Resultado** (*Exitoso*, *Fallido*, *Denegado*), **Departamento** y **Categoría**:
   *Invitaciones de cuenta, Acciones administrativas, Autenticación, Documentos, Registro de migrantes, Llaves y cifrado del registro, Retos de seguridad, Departamento declarado*.
3. Abre un evento para ver sus metadatos.

Qué revisar con regularidad:

- Muchos **Fallidos** de autenticación de una misma cuenta o IP (posible intento de entrada).
- **Accesos temporales** concedidos por mucho tiempo o fuera de horario.
- Desbloqueos de llaves fallidos (`registry.keys.unlock.failed`).
- Descargas de CSV de estadísticas y de expedientes ARCO.

## 7.5 Llave de firma de paquetes (solo admin)

En **Panel de administración → Llaves de seguridad** se **genera** o **rota** la llave con la que el servidor firma los paquetes de verificación de documentos ([manual 6](06-documentos-y-firmas.md)). Al rotar, escribe un motivo (mínimo 8 caracteres) y conserva las huellas anteriores para verificar exportaciones antiguas.
