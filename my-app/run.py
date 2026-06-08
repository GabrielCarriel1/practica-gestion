# Declarando nombre de la aplicación e inicializando, crear la aplicación Flask
import os

from app import app

# Importando todos mis Routers (Rutas)
from routers.router_login import *
from routers.router_home import *
from routers.router_page_not_found import *


# Ejecutando el objeto Flask
if __name__ == '__main__':
    app.run(
        debug=os.getenv("FLASK_DEBUG", "1") == "1",
        host=os.getenv("FLASK_HOST", "0.0.0.0"),
        port=int(os.getenv("FLASK_PORT", "5600"))
    )
