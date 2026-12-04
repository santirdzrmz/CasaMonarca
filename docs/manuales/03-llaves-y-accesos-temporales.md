# 3. Llaves de lectura y accesos temporales

**Para:** coordinadores, administradores y no coordinadores (operadores).

Este es el punto que más confunde, así que primero la idea y luego los pasos.

## 3.1 La idea en una frase

Los registros se guardan **cifrados**. Cualquiera puede **guardar** un registro, pero para **leerlo** hace falta una llave privada que el servidor **no tiene**:

- **Coordinadores y administradores** la traen en su **archivo de llave personal** y la desbloquean al empezar a trabajar.
- **No coordinadores** no tienen llave propia: un coordinador les **presta acceso a un solo registro**, por un tiempo limitado.
- **Voluntarios** no leen nada: solo capturan.

Piensa en una caja fuerte con ranura: cualquiera mete papeles por la ranura, pero solo quien tiene la combinación la abre.

| | Voluntario | No coordinador | Coordinador / admin |
|---|---|---|---|
| Guardar registros | Sí | Sí | Sí |
| Leer registros | No | Solo los que le prestan, por minutos u horas | Sí, tras desbloquear |
| Prestar accesos | No | No | Sí |

Hay dos juegos de llaves: **Candidatos** (registros aún no aprobados) y **Procesados** (aprobados y solicitudes ARCO).

## 3.2 Desbloquear tus llaves (coordinador y admin)

Necesitas tu **archivo de llave personal** (lo entrega el administrador en persona) y **su contraseña** (la eliges tú cuando el administrador crea el archivo; mínimo 12 caracteres y distinta a la de tu cuenta).

1. Abre una pantalla que necesita leer datos, por ejemplo **Estadísticas** o **Revisión y aprobación**.
2. Aparece el recuadro *"Esta vista necesita tus llaves del registro…"*.
3. En **Archivo de llave**, elige tu archivo.
4. En **Contraseña del archivo de llave**, escribe su contraseña.
5. Pulsa **Desbloquear llaves**.
6. Arriba verás *"Llaves desbloqueadas en esta sesión: Candidatos, Procesados"* y cuánto tiempo les queda (60 minutos por defecto).

Al terminar, pulsa **Bloquear llaves**. Las llaves también se borran solas al vencer el tiempo o al cerrar sesión.

> Guarda el archivo de llave en una memoria USB o en una carpeta personal, **nunca** en carpetas compartidas ni por correo. Sin la contraseña no sirve, pero tampoco lo regales.

## 3.3 Pedir un acceso temporal (no coordinador)

1. Abre **Revisión y aprobación**. Arriba está **Acceso temporal a un registro**.
2. Ahí aparece **tu huella de sesión**: un código de 12 caracteres. Cambia cada vez que inicias sesión.
3. Elige el tipo (**Registro** o **ARCO**), escribe el **Número de registro** y, si quieres, el **Motivo**.
4. Pulsa **Solicitar acceso**. El estado queda en *"Esperando a un coordinador"*.
5. Llama o habla en persona con un coordinador y **léele tu huella**. Nunca la mandes por chat.
6. Cuando lo conceda, podrás leer **solo ese registro** durante el tiempo indicado.

## 3.4 Conceder un acceso (coordinador y admin)

Requiere tus llaves desbloqueadas (3.2).

1. En **Revisión y aprobación**, sección **Solicitudes de acceso temporal**.
2. Pide al operador que te **lea su huella** por teléfono o en persona.
3. Escríbela en **Huella que te leyó** y comprueba que **coincide** con la que aparece en pantalla. Si no coincide, **no concedas**: alguien podría estar suplantándolo.
4. Elige la **Duración** (de 5 minutos a 8 horas). Da solo el tiempo necesario.
5. Pulsa **Conceder**, o **Denegar** si no procede.
6. En **Accesos activos** puedes **Revocar** cualquier acceso antes de que venza.

## 3.5 Cuándo deja de funcionar un acceso

- Al vencer el tiempo.
- Si el coordinador lo revoca.
- Si el operador cierra sesión (su llave de sesión desaparece).
- Si el registro cambia (se vuelve a cifrar): hay que pedir otro.

## 3.6 Por qué se lee la huella en voz alta

La huella demuestra que la llave en pantalla es realmente la del operador, y no una que alguien metió en su lugar. Compararla por **otro canal** (voz o en persona) impide que un atacante que controle el servidor se haga pasar por él. Cada concesión queda **firmada** por el coordinador y registrada en la bitácora (pedido, concedido, negado, revocado y cada uso).

## Problemas frecuentes

| Problema | Qué hacer |
|---|---|
| *"No se pudieron desbloquear las llaves"* | Revisa que sea **tu** archivo y la contraseña **del archivo**, no la de tu cuenta. |
| Me sale error 423 / *llaves bloqueadas* | Venció el tiempo de desbloqueo. Desbloquea otra vez. |
| La huella no coincide | No concedas. Pide al operador cerrar sesión, volver a entrar y repetir; si sigue sin coincidir, avisa a TI. |
| Perdí mi archivo de llave o su contraseña | Avisa al administrador: revocará tu llave y te generará otra. Los datos no se pierden. |
