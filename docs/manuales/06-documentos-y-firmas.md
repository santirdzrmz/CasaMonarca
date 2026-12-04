# 6. Documentos, firmas y verificación

**Para:** todos pueden cargar y consultar; coordinadores y administradores firman y suben nuevas versiones.

## 6.1 Cargar un documento

1. Menú **Carga de documentos**.
2. Escribe el **Título del documento** (opcional; si lo dejas vacío se usa el nombre del archivo).
3. Arrastra el archivo al recuadro o haz clic para buscarlo. La pantalla indica el tamaño máximo.
4. Pulsa **Cargar documento**.
5. Verás *"Carga registrada"*. Pulsa **Abrir espacio de documentos** para verlo.

Quien carga queda como propietario inicial. Los archivos se guardan en un disco privado del servidor.

## 6.2 Consultar un documento

1. Menú **Documentos / VCS**.
2. Elige un documento de **Documentos disponibles**.
3. Verás su estado, quién lo cargó, la última actualización y el **hash** (huella digital del archivo) de cada versión.
4. **Descargar archivo actual** para bajarlo.

## 6.3 Firmar una versión (coordinador y admin)

1. En el **Panel** aparecen tus **Firmas pendientes**. Pulsa **Abrir para firmar**, o abre el documento desde Documentos.
2. En **Confirmar firma del documento** revisa el **Hash del documento** y la **CURP** que quedará ligada a tu firma.
   - Si no tienes CURP asignada, la firma registrará que no se proporcionó. Un administrador puede asignarla.
3. Pulsa **Firmar con llave de acceso** y toca tu YubiKey.

La firma queda ligada criptográficamente a **esa versión exacta**: si el archivo cambia, la firma ya no coincide.

## 6.4 Subir una nueva versión (coordinador y admin)

1. En el documento, pulsa **Cargar nueva versión**.
2. Elige el archivo y confirma con tu llave de acceso.
3. La versión anterior queda en el historial con su autoría, fecha y tamaño. Las firmas anteriores siguen valiendo para su versión.

## 6.5 Verificar que un documento no fue alterado

**Dentro del sistema (lo normal):** en el documento o la versión, usa la verificación local. El navegador calcula el hash del archivo y lo compara con la firma guardada.

**Fuera del sistema (auditoría):**

1. Descarga el **paquete de verificación** de la versión firmada (es un `.zip`).
2. Descomprímelo en una carpeta.
3. Abre `verify.html` con el navegador.
4. Arrastra o elige el archivo del documento que viene en el paquete.
5. La página indica si el archivo coincide con la firma y si el paquete está firmado por el servidor.

> Úsalo para entregar evidencia a alguien externo (auditoría, legal). En el día a día basta con la verificación dentro del sistema.

## 6.6 Eliminar

**Eliminar permanentemente** no se puede deshacer y pide llave de acceso. Úsalo solo cuando esté autorizado.
