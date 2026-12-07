===============================================================================
 SISTEMA DE REGISTRO Y ESTADÍSTICAS DE USUARIOS EN CASA MONARCA
 Versión 1.0.0 - 4 de diciembre de 2026
===============================================================================

1. NOMBRE DEL PROYECTO
----------------------
Casa Monarca - Gestor de identidades y registro protegido de personas migrantes.
Repositorio: https://github.com/santirdzrmz/CasaMonarca


2. DESCRIPCIÓN BREVE
--------------------
Aplicación web para Casa Monarca. Ayuda Humanitaria al Migrante, A.B.P. que
sustituye el formulario de Google Forms con el que se registraba a las personas
migrantes. El personal se identifica con contraseña más un segundo factor (TOTP
o llave física WebAuthn/YubiKey). Los registros se cifran con llaves públicas:
el servidor puede guardarlos, pero solo quien tiene la llave privada puede
leerlos. Toda acción sensible se firma y queda en una bitácora de solo anexar.


3. CARACTERÍSTICAS PRINCIPALES
------------------------------
- Registro de personas migrantes con flujo:
  borrador -> pendiente de revisión -> pendiente de aprobación -> aprobado o
  rechazado, con ciclo de correcciones.
- Cifrado de sobre: AES-256-GCM por registro; la llave de datos se envuelve
  con la llave pública X25519 del dominio (candidatos "cand" o procesados
  "proc"). Al aprobar, el registro se vuelve a sellar con la llave "proc".
- Llaves por usuario: archivo de llave personal (X25519 + Ed25519, protegido
  con Argon2id). Accesos temporales firmados para personal operativo.
- Cuatro roles: administrador, coordinador, no coordinador y voluntario.
- Invitaciones verificadas fuera de banda, TOTP y llaves físicas.
- Atribución por departamento en cada cambio (cabecera X-Acting-Department).
- Estadísticas con filtros (fecha, edad, estancia), servicios solicitados por
  área y exportación CSV.
- Registro de egreso del albergue.
- Derechos ARCO (acceso, rectificación, cancelación): solicitudes firmadas con
  decisión de coordinación y administración; la cancelación anonimiza.
- Documentos de soporte con firma y paquete de verificación.
- Bitácora de auditoría de solo anexar.
- Interfaz bilingüe (español e inglés).


4. REQUISITOS DE INSTALACIÓN
----------------------------
Opción recomendada (Docker):
  - Docker Desktop con Docker Compose
  - Git

Sin Docker:
  - PHP 8.3 con extensiones sodium, openssl, pdo_mysql, mbstring, gd y zip
  - Composer 2
  - MySQL 5.7.44 (misma versión que el servidor HostGator)
  - Node.js 24 y npm 11

Solo para el administrador de llaves:
  - age y age-plugin-yubikey, y una YubiKey


5. INSTALACIÓN
--------------
Con Docker (desde la raíz del repositorio):

    git clone https://github.com/santirdzrmz/CasaMonarca.git
    cd CasaMonarca
    ./scripts/dev-init.sh

El script construye los contenedores, instala dependencias y ejecuta
"migrate:fresh --seed" (borra la base local).

Sin Docker:

    cd API
    composer install
    cp .env.example .env
    php artisan key:generate
    php artisan migrate --seed
    php artisan serve

    cd ../Web
    npm install
    npm run dev


6. CONFIGURACIÓN
----------------
API (archivo API/.env; Docker usa API/.env.dev):
  APP_KEY                              Llave de Laravel, distinta por entorno.
  DB_HOST, DB_DATABASE, DB_USERNAME,   Conexión a MySQL.
  DB_PASSWORD
  LOCAL_ADMIN_EMAIL,                   Administrador inicial (solo APP_ENV=local).
  LOCAL_ADMIN_PASSWORD
  DEPARTMENT_ATTRIBUTION_ENFORCED      Mantener en true.
  REGISTRY_ENCRYPTION_ENABLED          Activa el cifrado con llaves por usuario.
  REGISTRY_PK_CAND_ID / _PUBLIC        Llave pública del dominio de candidatos.
  REGISTRY_PK_PROC_ID / _PUBLIC        Llave pública del dominio de procesados.
  REGISTRY_SESSION_KEY_TTL             Duración de las llaves desbloqueadas.
  FEATURE_ARCO_ENABLED                 Activa el módulo ARCO.

Interfaz (archivo Web/.env): VITE_API_BASE_URL, API_PROXY_TARGET,
VITE_ARCO_ENABLED, VITE_ARCO_ENABLED_TYPES, VITE_MIGRANT_DOCUMENTS_ENABLED.

Las llaves privadas de dominio NUNCA van en .env ni en el servidor. Se generan
en la computadora del administrador con "php artisan registry:keys-init".
Perder todas las copias de una llave privada destruye los datos que protege.


7. USO BÁSICO
-------------
1. Abrir http://localhost:5173 (API en http://localhost:8080).
2. Iniciar sesión con el administrador local definido en API/.env.dev.
3. Completar la inscripción de seguridad (TOTP o llave física).
4. Invitar personal desde "Invitaciones" y asignar departamentos:
       php artisan users:departments <correo> information_technology
5. Capturar un registro en "Registro de migrantes" y enviarlo a revisión.
6. Revisar, aprobar y consultar estadísticas según el rol.
7. Para la demostración local de llaves por usuario:
       php artisan registry:demo-setup
   (ver API/docs/operations/registry-poc-demo.md; borra la base local).

Los manuales de usuario por rol están en docs/manuales/ (Markdown y PDF).


8. ÁRBOL DEL PROYECTO
---------------------
CasaMonarca/
|-- API/                    Laravel 13, PHP 8.3
|   |-- app/                Controladores, servicios, modelos, middleware,
|   |                       comandos de consola
|   |   `-- Services/Security/Encryption/   Cifrado y llaves
|   |-- config/             registry_encryption.php, features.php, ...
|   |-- database/           Migraciones (35) y seeders
|   |-- docs/               Arquitectura, autorización y operación
|   |-- routes/api.php      Rutas de la API
|   |-- scripts/            Respaldo cifrado y despliegue
|   `-- tests/              Pruebas PHPUnit (Feature y Unit)
|-- Web/                    React 19, Vite 8, TypeScript
|   |-- src/lib/            Cliente de la API
|   |-- src/pages/          Pantallas
|   `-- src/config/appRoutes.ts   Rutas y roles
|-- docs/manuales/          Manuales de usuario por rol
|-- entregables/            Reportes, manual de desarrollo, SDK y
|                           entrega-final/ (Gantt, bitácora, firma)
|-- scripts/                dev-init.sh y despliegue a staging
|-- compose.yaml            Entorno Docker de desarrollo
|-- .github/workflows/      Integración continua
|-- README.txt              Este archivo
|-- CHANGELOG.txt           Historial de versiones
|-- TODO.txt                Pendientes
|-- AUTHORS.txt             Desarrolladores y contacto
|-- FIRMA-DE-CONFORMIDAD.txt  Firma de conformidad de entrega del equipo
`-- LICENSE                 GNU GPL v3


9. CONTRIBUCIONES
-----------------
1. Crear una rama desde main: feature/<tema> o fix/<tema>.
2. Seguir el estilo existente: Laravel Pint en PHP, ESLint en TypeScript,
   textos de la interfaz con t("en", "es").
3. Agregar pruebas para cada cambio y ejecutar la batería completa.
4. Usar solo datos sintéticos (php artisan registry:synthetic).
5. Abrir un pull request hacia staging; requiere una aprobación y CI en verde.
6. Nunca subir llaves privadas, archivos .env reales ni respaldos.


10. PRUEBAS BÁSICAS
-------------------
API (requiere MySQL y API/.env.testing apuntando a casamonarca_api_test):

    cd API
    composer validate --strict
    php artisan test

Interfaz:

    cd Web
    npm ci
    npm run lint
    npm run typecheck
    npm test
    npm run build

Las mismas pruebas corren en GitHub Actions en cada push a main y staging.


11. LICENCIA
------------
Este proyecto se distribuye bajo la Licencia Pública General de GNU, versión 3
(GPL v3). Ver el archivo LICENSE.


12. CONTACTO
------------
Ver AUTHORS.txt para los nombres de los desarrolladores y sus correos.
Reportes de errores: https://github.com/santirdzrmz/CasaMonarca/issues
