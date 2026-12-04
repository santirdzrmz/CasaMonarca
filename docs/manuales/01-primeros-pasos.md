# 1. Primeros pasos: crear tu cuenta e iniciar sesión

**Para:** todos los roles.

## 1.1 Lo que necesitas

- El **enlace de invitación** que te mandó un coordinador o administrador. Vence en pocas horas (entre 1 y 48).
- Un celular con una **app de autenticación** (Google Authenticator, Microsoft Authenticator o Authy).
- Si serás **coordinador o administrador**: una **llave de seguridad** (YubiKey) entregada por la organización.
- Un navegador actualizado (Chrome, Edge o Firefox).

> Antes de mandarte el enlace, quien te invita confirma tu identidad por teléfono o en persona. Si te llega un enlace que no esperabas, no lo uses y avisa.

## 1.2 Crear la cuenta

1. Abre el enlace de invitación. La página revisa que siga vigente.
   - Si dice *"El enlace de invitación ya no está disponible"*, pide uno nuevo a quien te invitó.
2. Revisa el **rol** y el **correo** asignados que aparecen arriba. No se pueden cambiar.
3. Escribe tu **nombre completo** y una **contraseña** de al menos 8 caracteres (mejor una frase larga). Repítela.
4. Pulsa **Canjear invitación**.
5. La pantalla final muestra qué factores de seguridad son **obligatorios** para tu rol. Pulsa **Continuar al inicio de sesión**.

## 1.3 Primer inicio de sesión

1. Escribe tu correo y contraseña y pulsa **Iniciar sesión**.
2. Entrarás al **Panel**. Mientras falten factores obligatorios verás *"Configuración de seguridad requerida"* y no podrás abrir los módulos de migrantes.

### Activar TOTP (código de 6 dígitos)

1. En el Panel, sección **Configuración de TOTP**, pulsa **Generar configuración TOTP**.
2. Abre tu app de autenticación → *Agregar cuenta* → *Escanear código QR* y escanea el código de la pantalla.
   - Si no puedes escanear, copia el **Secreto** a mano en la app.
3. Escribe el código de 6 dígitos que muestra la app y pulsa verificar.
4. El estado cambia de *faltante* a *inscrito*.

### Registrar tu llave de seguridad (coordinación y administración)

1. En el Panel, en la sección de llaves de acceso, pulsa el botón para registrar una llave.
2. El navegador pedirá que conectes la YubiKey y **toques** su botón (o la acerques al celular si es NFC). Si te pide un PIN, escríbelo.
3. El estado cambia a *inscrita*.

> Si el navegador dice *"WebAuthn solo está disponible en un contexto seguro"*, estás entrando por una dirección no válida. Usa siempre la dirección oficial (con `https://`).

## 1.4 Iniciar sesión los siguientes días

1. Correo y contraseña → **Iniciar sesión**.
2. Luego, una de dos:
   - Escribe el código de 6 dígitos de tu app y pulsa **Verificar código**, o
   - Pulsa **Iniciar sesión con llave de seguridad** y toca tu YubiKey.

## 1.5 Elegir tu departamento

Arriba de las pantallas donde se hacen cambios aparece **Departamento con el que actúas**.

1. Elige tu departamento de la lista.
2. Queda guardado y se registra en **cada cambio** que hagas.
3. Si dice *"Sin departamento asignado"*, pide a un administrador que te asigne uno. Hasta entonces no podrás guardar cambios.

## 1.6 Cerrar sesión

Pulsa **Cerrar sesión** en el Panel al terminar, sobre todo en computadoras compartidas. Al cerrar sesión también se borran las llaves de lectura que hayas desbloqueado.

## Problemas frecuentes

| Problema | Qué hacer |
|---|---|
| El código TOTP siempre es inválido | Revisa que la hora del celular esté en automático. El código cambia cada 30 s; escribe el actual. |
| Perdí el celular o la YubiKey | Avisa a un administrador: restablecerá tu TOTP o revocará la llave, y volverás a inscribirte. |
| Olvidé la contraseña | Un administrador puede emitirte un enlace para restablecerla. |
| *"Cuenta suspendida"* | Habla con administración. |
