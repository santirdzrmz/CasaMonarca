# 5. Estadísticas y exportación a CSV

**Para:** coordinadores y administradores.

## 5.1 Qué muestra

Cifras de los registros **aprobados** (y de los anonimizados por ARCO, solo como conteo). Nunca muestra personas individuales.

- Llegadas y egresos por mes.
- Nacionalidad (las 10 principales y "Otros países").
- Género, estado civil, nivel educativo, sabe leer y escribir.
- Días entre la entrada a México y la llegada a Monterrey (mediana y rango).
- Destino final.
- En albergue vs. egresados, y estancia mediana.

Las respuestas vacías aparecen como **"Sin respuesta"**, en gris y al final.

## 5.2 Abrir el tablero

1. Menú **Espacio de migrantes → Estadísticas**.
2. Si aparece *"Esta vista necesita tus llaves del registro"*, desbloquéalas con tu archivo de llave ([manual 3](03-llaves-y-accesos-temporales.md)).

## 5.3 Filtrar

Todos los filtros afectan a **todo** el tablero:

| Filtro | Cómo funciona |
|---|---|
| **Fecha de atención** | Por día de llegada a Casa Monarca: *Últimos 30 días*, *Últimos 3 meses*, *Últimos 12 meses*, *Todo* o *Personalizado* (desde – hasta). |
| **Edad (años), de – a** | Puedes dejar uno vacío. Quienes no tienen edad ni fecha de nacimiento quedan fuera y se reporta cuántos. |
| **Ingreso / egreso** | *Todos*, *En albergue* (sin egreso) o *Egresados*. |

> El dato de México → Monterrey excluye registros sin alguna de las dos fechas, o con la llegada **antes** de la entrada a México (dato inconsistente). El tablero indica cuántos excluyó: si son muchos, conviene corregir esos registros.

## 5.4 Descargar CSV

1. Ajusta los filtros.
2. Pulsa **Descargar CSV**.
3. Ábrelo en Excel o Google Sheets. Está organizado en **bloques de columnas lado a lado**:
   - Fila 1: nombre de cada bloque (Filtros, Resumen, Por mes, Género, Nacionalidad…).
   - Fila 2: encabezados (`Categoría, Personas, %`; en "Por mes": `Mes, Ingresos, Egresos`).
   - Debajo, los datos. Hay una columna vacía entre bloques.
4. Cada descarga queda en la bitácora con los filtros usados.

> Si los acentos se ven raros en Excel, usa *Datos → Desde texto/CSV* y elige codificación UTF-8.
