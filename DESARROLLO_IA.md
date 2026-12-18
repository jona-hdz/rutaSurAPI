# Registro de Uso de IA (DESARROLLO_IA.md)

Durante el desarrollo de `rutaSurAPI` se utilizo apoyo de IA de forma puntual para los siguientes temas:

## 1. Configuracion de MySQL con variables de entorno
- Se consulto como mover `SECRET_KEY`, `DEBUG` y las credenciales de MySQL (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`) fuera de `settings.py` usando `python-dotenv`.
- Se siguio la recomendacion de crear `.env` para los datos locales, `.env.example` como plantilla sin credenciales reales y `.gitignore` para evitar subir `.env` al repositorio.

## 2. Dudas puntuales en `serializers.py`
- Se consultaron dudas sobre como validar y normalizar el formato del `rut` y la `patente` usando metodos `validate_<campo>`.
- Se reviso como implementar la validacion a nivel de objeto (`validate`) en `OrdenTrabajoSerializer` para bloquear categorias inactivas (`activa=False`) y exigir al menos 15 caracteres en `diagnostico` al pasar a estado `FINALIZADA`, considerando tambien actualizaciones parciales (`PATCH`).
- Se confirmo como mostrar campos de lectura adicionales en `GET` (`propietario_nombre`, `vehiculo_patente` y `categoria_nombre`) manteniendo los IDs de las claves foraneas.

## 3. Resolucion de algunos errores
- **Lectura de variables de entorno:** al migrar la configuracion de MySQL a `.env`, se reviso la carga correcta de `load_dotenv(BASE_DIR / '.env')` y la coincidencia de los nombres de las variables.

## 4. Coleccion de pruebas JSON
- Se genero la coleccion de pruebas `RutaSurAPI_Pruebas.postman_collection.json` en formato compatible con Postman y Thunder Client para verificar las operaciones CRUD (`200`, `201`, `204`), las reglas de validacion (`400 Bad Request`) y las consultas a IDs inexistentes (`404 Not Found`).