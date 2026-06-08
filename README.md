# Practica 2: CRUD con Python, MySQL y Docker

Proyecto base adaptado para la practica de **Gestion de Codigo Fuente y Gestion
de Entornos**. Incluye una aplicacion Flask con operaciones CRUD, conexion a
MySQL, rediseño visual de pantallas principales e infraestructura con Docker
Compose.

## Repositorio

[https://github.com/GabrielCarriel1/practica-gestion](https://github.com/GabrielCarriel1/practica-gestion)

## Vista previa

Guarda las capturas nuevas en la carpeta `docs/screenshots/` con estos nombres
para que se muestren automaticamente en GitHub:

![Inicio de sesion](docs/screenshots/login.png)

![Pantalla de bienvenida](docs/screenshots/bienvenida.png)

![Lista de empleados](docs/screenshots/lista-empleados.png)

![Registro de empleados](docs/screenshots/registro-empleados.png)

## Cambios realizados

- Rediseño de la pantalla de inicio de sesion.
- Nueva pantalla de bienvenida para el panel principal.
- Rediseño de la lista de empleados.
- Rediseño del formulario de registro de empleados.
- Conexion Python a MySQL configurable por variables de entorno.
- Dockerfile para empaquetar la aplicacion Flask.
- `docker-compose.yml` para levantar Flask y MySQL.
- Persistencia de datos mediante volumen Docker.
- Carga inicial de la base de datos desde `my-app/BD/crud_python.sql`.

## Requerimientos

- Docker Desktop.
- Soporte de virtualizacion activo en BIOS/Windows.
- Git.

## Ejecucion con Docker

1. Abre Docker Desktop y espera a que el motor este iniciado.

2. Entra a la carpeta del proyecto:

   ```bash
   cd C:\Users\UNEMI-LR09\CRUD-COMPLETO-con-Python-MySQL-y-un-Dashboard
   ```

3. Construye e inicia los contenedores:

   ```bash
   docker compose up --build
   ```

4. Accede desde el navegador:

   [http://127.0.0.1:5600/](http://127.0.0.1:5600/)

5. Credenciales de prueba:

   ```text
   Email: demo@gmail.com
   Clave: 123456
   ```

## Base de datos

El servicio MySQL se levanta con la base `crud_python`. El archivo
`my-app/BD/crud_python.sql` se ejecuta automaticamente la primera vez que se
crea el contenedor de base de datos.

Datos de conexion dentro de Docker:

```text
Host: db
Puerto: 3306
Usuario: root
Clave: root
Base de datos: crud_python
```

Datos de conexion desde una herramienta local como MySQL Workbench:

```text
Host: 127.0.0.1
Puerto: 3307
Usuario: root
Clave: root
Base de datos: crud_python
```

## Persistencia

La informacion de MySQL se conserva en el volumen Docker `mysql_data`. Por eso
los registros no se pierden al detener y volver a iniciar el entorno.

Para detener los contenedores:

```bash
docker compose down
```

Para eliminar tambien el volumen de base de datos:

```bash
docker compose down -v
```

## Evidencias sugeridas para el informe

- Captura de Docker Desktop con los contenedores activos.
- Captura del comando `docker compose up --build`.
- Captura de la pantalla de inicio de sesion.
- Captura de la pantalla de bienvenida.
- Captura de la lista de empleados.
- Captura del formulario de registro de empleados.
- Captura de MySQL con la base `crud_python` cargada.
- Captura de una prueba de persistencia despues de apagar y levantar el entorno.

## Autor

Gabriel Carriel
