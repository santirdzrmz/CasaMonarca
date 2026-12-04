# 8. Custodia de llaves de cifrado (manual técnico del administrador)

**Para:** administradores con YubiKey y personal de TI. Requiere usar la terminal.

> **Advertencia:** si se pierden **todas** las copias de las llaves privadas de dominio (`pk_*.age`) o la YubiKey que las abre, los registros cifrados **no se pueden recuperar nunca**. Ten siempre una **segunda YubiKey** de respaldo guardada en otro lugar.

Para entender el modelo, lee primero el [manual 3](03-llaves-y-accesos-temporales.md). La referencia completa está en [`API/docs/operations/registry-user-keys.md`](../../API/docs/operations/registry-user-keys.md).

## 8.1 Qué hay que custodiar

| Pieza | Dónde vive | Si se pierde |
|---|---|---|
| Llaves privadas de dominio `pk_cand-N`, `pk_proc-N` (`.age`) | Computadora del administrador + respaldo offline | Pérdida total de los datos (si no hay respaldo) |
| YubiKey(s) con la identidad `age` | Con el administrador; la segunda, en caja fuerte | Sin la segunda, igual que arriba |
| Llaves **públicas** de dominio | `.env` del servidor (no son secretas) | Se regeneran desde las privadas |
| Archivo de llave personal de cada coordinador | Con esa persona | Se revoca y se emite otro; no se pierden datos |
| `APP_KEY` del servidor | `.env` del servidor | Se pierden las sesiones y los motivos de egreso cifrados |

## 8.2 Herramientas

- PHP 8.3 y el proyecto configurado contra la base de datos del entorno (`php artisan` funciona).
- [`age`](https://github.com/FiloSottile/age) y `age-plugin-yubikey` en la computadora del administrador.
- Las llaves privadas **nunca se copian al servidor** ni se suben al repositorio.

Crear la identidad `age` en la YubiKey (una vez por YubiKey):

```bash
age-plugin-yubikey            # asistente: genera la identidad en la YubiKey
age-plugin-yubikey --list     # muestra el destinatario (age1yubikey1…)
age-plugin-yubikey --identity > ~/casamonarca/yubikey-1.txt   # archivo de identidad (no es secreto sin la YubiKey)
```

Repite con la segunda YubiKey y usa **ambos** destinatarios al cifrar, para que cualquiera de las dos abra las llaves.

## 8.3 Puesta en marcha (una sola vez)

1. **Generar las llaves de dominio** en la computadora del administrador:

   ```bash
   php artisan registry:keys-init --private-dir=~/casamonarca/llaves --age-recipient=age1yubikey1...
   ```

   Copia las llaves **públicas** que imprime al `.env` del servidor.
   (`--plain` guarda las privadas sin cifrar: **solo para desarrollo**.)

2. **Migrar la base de datos:** `php artisan migrate`.

3. **Dar de alta a cada coordinador y administrador** (con la persona presente):

   ```bash
   php artisan registry:keys-enroll coordinadora@ejemplo.org --out=coordinadora.key
   ```

   - La **persona** escribe la contraseña de su archivo (mínimo 12 caracteres). Tú no la conoces.
   - El comando imprime una **huella**. Anótala y léela en voz alta con la persona.
   - Entrégale el archivo `.key` en mano (USB). Bórralo de tu equipo después.

4. **Entregarle las llaves de dominio**, confirmando la huella:

   ```bash
   php artisan registry:keys-grant coordinadora@ejemplo.org \
     --fingerprint=XXXXXXXXXXXX \
     --private-dir=~/casamonarca/llaves \
     --age-identity=~/casamonarca/yubikey-1.txt \
     --domains=cand,proc --days=90
   ```

   Tocarás la YubiKey para abrir las privadas. La entrega **vence en 90 días**: agenda renovarla.

5. **Activar el cifrado** en el `.env`: `REGISTRY_ENCRYPTION_ENABLED=true` y `REGISTRY_ENCRYPTION_WRITE_PLAINTEXT=true` (aún guarda la copia en claro como red de seguridad).

6. **Cifrar los registros existentes**:

   ```bash
   php artisan registry:encrypt-backfill --dry-run --private-dir=~/casamonarca/llaves --age-identity=~/casamonarca/yubikey-1.txt
   php artisan registry:encrypt-backfill          --private-dir=~/casamonarca/llaves --age-identity=~/casamonarca/yubikey-1.txt
   ```

7. **Probar**: un coordinador desbloquea y lee; un voluntario no puede; un operador pide acceso, se le concede y lee solo ese registro.

8. **Probar la recuperación** con la **segunda** YubiKey (abrir una llave privada con ella).

9. Solo después de 7 y 8: `--purge-plaintext` en el backfill y `REGISTRY_ENCRYPTION_WRITE_PLAINTEXT=false`.

## 8.4 Operación diaria

| Situación | Comando |
|---|---|
| Nuevo coordinador | `keys-enroll` + `keys-grant` (pasos 3 y 4) |
| Renovar entrega vencida (cada 90 días) | `keys-grant` de nuevo, con la misma huella |
| Coordinador perdió archivo o contraseña | `keys-enroll <email> --replace` + `keys-grant` |
| Baja o sospecha de robo del archivo | `php artisan registry:keys-revoke <email>` |
| Auditoría de llaves | `php artisan registry:keys-trace` |

`keys-enroll --replace` deja la llave anterior en el historial y revoca sus entregas.

## 8.5 Rotación de llaves de dominio

Hazla si sospechas que una llave privada se filtró, o como práctica periódica.

```bash
php artisan registry:keys-init --generation=2 --private-dir=~/casamonarca/llaves --age-recipient=age1yubikey1...
# actualizar las llaves públicas en el .env
php artisan registry:keys-rewrap --dry-run --private-dir=~/casamonarca/llaves --age-identity=~/casamonarca/yubikey-1.txt
php artisan registry:keys-rewrap          --private-dir=~/casamonarca/llaves --age-identity=~/casamonarca/yubikey-1.txt
# volver a entregar a cada coordinador
php artisan registry:keys-grant <email> --fingerprint=... --private-dir=... --age-identity=...
```

`keys-rewrap` solo vuelve a envolver la llave de cada registro; **no** toca el contenido. La carpeta de privadas debe contener la generación vieja y la nueva. Conserva la vieja hasta confirmar que `keys-trace` sale limpio.

## 8.6 Verificar que todo cuadra: `registry:keys-trace`

```bash
php artisan registry:keys-trace          # reporte legible
php artisan registry:keys-trace --json   # para guardar o procesar
```

Revisa los datos guardados, no solo la bitácora, y **termina con error** si algo no cuadra:

- La llave pública del `.env` es la misma cuya generación quedó registrada.
- Cada huella personal corresponde a sus llaves públicas.
- Cada sobre cifrado usa una llave efímera distinta (si se repite, alguien copió un sobre entre registros).
- Cada acceso temporal tiene una firma válida de quien lo concedió (si no, fue alterado).

Córrelo después de cada cambio de llaves y al menos una vez al mes. Guarda la salida `--json` en la bitácora operativa del equipo.

## 8.7 Respaldos

- **Base de datos:** `API/scripts/backup-database-encrypted.sh`, cifrado con `age`. La identidad privada para restaurar se guarda offline.
- **Llaves privadas de dominio:** copia la carpeta `~/casamonarca/llaves` (ya cifrada con `age`) en dos medios offline en lugares distintos.
- **Prueba de restauración:** al menos cada seis meses, restaura un respaldo en un entorno local y desbloquea con la segunda YubiKey.

## 8.8 Emergencias

| Situación | Qué hacer |
|---|---|
| Se perdió la YubiKey principal | Usa la segunda. Crea una nueva identidad en otra YubiKey, vuelve a cifrar las privadas para ella y guarda la de respaldo de nuevo. |
| Se filtró el archivo de un coordinador **y** su contraseña | `keys-revoke` inmediato, revisa la bitácora (`registry.keys.unlocked`) y rota las llaves de dominio (8.5). |
| El servidor fue comprometido | Rota `APP_KEY` y las llaves de dominio. Sin sesiones abiertas, el atacante no obtuvo llaves privadas, pero cualquier sesión activa en ese momento sí estuvo expuesta. |
| `keys-trace` reporta errores | No sigas operando cambios de llaves. Guarda la salida y revisa con TI qué registro o acceso falla. |

## 8.9 Lo que **no** cubre todavía

- Los archivos adjuntos, las exportaciones y el PDF del registro aún no usan este modelo de llaves.
- Los comandos de terminal escriben en la bitácora con `via: console`, pero anota también su ejecución en la bitácora operativa del equipo (fecha, quién, por qué).
