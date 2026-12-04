# Manuales de usuario de Casa Monarca

Guías paso a paso para el personal que usa el sistema. Cada manual indica al inicio para qué roles es.

## ¿Qué manual leo?

| Soy… | Lee, en este orden |
|---|---|
| **Voluntario** | [1. Primeros pasos](01-primeros-pasos.md) → [2. Registro de migrantes](02-registro-de-migrantes.md) |
| **No coordinador (operador)** | 1 → 2 → [3. Llaves y accesos temporales](03-llaves-y-accesos-temporales.md) → [4. Solicitudes ARCO](04-solicitudes-arco.md) |
| **Coordinador** | 1 → 2 → 3 → 4 → [5. Estadísticas](05-estadisticas.md) → [6. Documentos y firmas](06-documentos-y-firmas.md) → [7. Administración de cuentas](07-administracion-de-cuentas.md) (invitaciones) |
| **Administrador** | Todos, y además [8. Custodia de llaves (técnico)](08-custodia-de-llaves.md) |

## Los cuatro roles

| Rol | Qué hace en el sistema |
|---|---|
| Voluntario | Captura registros nuevos de migrantes. No puede leer registros ya guardados. |
| No coordinador | Revisa registros y los manda a aprobación o los devuelve. Lee registros cifrados solo con un acceso temporal. |
| Coordinador | Aprueba o rechaza registros, corrige registros, registra egresos, decide solicitudes ARCO, ve estadísticas e invita personal. |
| Administrador | Todo lo anterior, más cuentas, roles, bitácora, eliminación administrativa y custodia de las llaves de cifrado. |

## Glosario rápido

- **Llave de acceso (passkey / YubiKey):** llave física USB o NFC que se toca para confirmar acciones importantes. Sustituye a firmar en papel.
- **TOTP:** código de 6 dígitos que cambia cada 30 segundos en una app de autenticación (Google Authenticator, Microsoft Authenticator, Authy…).
- **Departamento:** área desde la que actúas (por ejemplo, Tecnologías de la información). Queda registrado en cada cambio.
- **Archivo de llave personal:** archivo que entrega el administrador a coordinadores y administradores para **leer** registros cifrados. Tiene su propia contraseña.
- **Huella:** código corto (12 caracteres) que identifica una llave. Se lee en voz alta para comprobar que nadie la suplantó.
- **ARCO:** derechos de Acceso, Rectificación, Cancelación y Oposición sobre datos personales (ley mexicana de protección de datos).
- **Bitácora:** registro de todo lo que pasa en el sistema. No se puede borrar ni editar.

## Reglas de oro

1. **Nunca compartas** tu contraseña, tu llave de acceso, tu app TOTP ni tu archivo de llave.
2. Si pierdes tu YubiKey o tu celular, **avisa de inmediato** a un administrador para que la revoque.
3. Usa solo datos reales dentro del sistema oficial; para pruebas usa datos inventados.
4. Toda acción queda en la bitácora con tu nombre y tu departamento.
