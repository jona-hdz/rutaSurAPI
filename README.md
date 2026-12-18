# RutaSur Fleet & Service API (rutaSurAPI)

API RESTful desarrollada con Django y Django REST Framework (DRF) conectada a MySQL para la gestion de clientes, categorias de servicio, vehiculos y ordenes de trabajo del taller RutaSur.

## Estructura del proyecto

- `rutaSurAPI/`: configuracion principal del proyecto (`settings.py`, `urls.py`).
- `AppTaller/`: aplicacion con modelos (`models.py`), serializers con validaciones (`serializers.py`), vistas con Mixins (`views.py`) y rutas (`urls.py`).
- `.env.example`: plantilla de variables de entorno.
- `Dump20261218.sql`: respaldo de la base de datos MySQL con tablas y datos precargados.
- `requirements.txt`: dependencias del proyecto.

## Instalacion y ejecucion

1. Clonar el repositorio y entrar a la carpeta del proyecto:
```bash
git clone <url-del-repositorio>
cd rutaSurAPI
```

2. Crear y activar entorno virtual (opcional) e instalar dependencias:
```bash
pip install -r requirements.txt
```

3. Configurar variables de entorno:
   Copiar `.env.example` como `.env` y completar con tus credenciales locales de MySQL y tu `SECRET_KEY`:
```env
SECRET_KEY=tu_clave_secreta
DEBUG=True
DB_NAME=db_rutasurapi
DB_USER=admin
DB_PASSWORD=tu_password
DB_HOST=127.0.0.1
DB_PORT=3306
```

4. Base de datos:
   - Opcion A: importar `Dump20261218.sql` en MySQL Workbench (incluye creacion de base de datos, tablas y datos de prueba).
   - Opcion B: crear la base de datos vacia en MySQL y aplicar migraciones:
```bash
python manage.py migrate
```

5. Iniciar el servidor:
```bash
python manage.py runserver
```

La API quedara disponible en `http://127.0.0.1:8000/api/`.

## Endpoints disponibles

Todos los recursos soportan `GET`, `POST`, `PUT`, `PATCH` y `DELETE`:

| Recurso | Endpoints | Descripcion |
| --- | --- | --- |
| Clientes | `/api/clientes/` y `/api/clientes/<id>/` | CRUD de clientes con validacion de RUT y correo unico |
| Categorias | `/api/categorias/` y `/api/categorias/<id>/` | CRUD de categorias de servicio. Filtro opcional: `?activa=true` o `?activa=false` |
| Vehiculos | `/api/vehiculos/` y `/api/vehiculos/<id>/` | CRUD de vehiculos asociados a un cliente. En GET incluye `propietario_nombre` |
| Ordenes | `/api/ordenes/` y `/api/ordenes/<id>/` | CRUD de ordenes de trabajo. En GET incluye `vehiculo_patente` y `categoria_nombre` |

## Ejemplos de payload JSON

### Crear Cliente (`POST /api/clientes/`)
```json
{
    "rut": "12345678-9",
    "nombre": "Carlos Perez",
    "correo": "carlos@correo.cl",
    "telefono": "912345678"
}
```

### Crear Categoria de Servicio (`POST /api/categorias/`)
```json
{
    "nombre": "Mantencion Preventiva",
    "descripcion": "Cambio de aceite, filtros y revision general",
    "activa": true
}
```

### Crear Vehiculo (`POST /api/vehiculos/`)
```json
{
    "patente": "BBCD12",
    "marca": "Toyota",
    "modelo": "Corolla",
    "anio": 2019,
    "propietario": 1
}
```

### Crear Orden de Trabajo (`POST /api/ordenes/`)
```json
{
    "folio": "OT-007",
    "vehiculo": 1,
    "categoria": 1,
    "diagnostico": "Cambio de pastillas delanteras y revision completa de frenos",
    "costo_total": "85000.00",
    "estado": "INGRESADA"
}
```

## Validaciones implementadas

- **Cliente:** RUT sin espacios, con guion verificador y normalizado antes de guardar; `rut` y `correo` unicos.
- **Vehiculo:** `anio` entre 1960 y 2027; `patente` normalizada a mayusculas, alfanumerica y minimo 6 caracteres.
- **OrdenTrabajo:** `costo_total` mayor a 0; no permite asociar categorias inactivas (`activa=False`); no permite guardar estado `FINALIZADA` si `diagnostico` tiene menos de 15 caracteres.
- **Integridad referencial:** `Vehiculo.propietario` usa `CASCADE`; `OrdenTrabajo.vehiculo` y `OrdenTrabajo.categoria` usan `PROTECT`.