# Regalo Ideal

## Descripción

Aplicación de consola que permite encontrar regalos según el presupuesto y los gustos del usuario, consultar un catálogo y guardar regalos favoritos.

## Objetivo

Ayudar a las personas a encontrar un regalo adecuado sin superar su presupuesto.

## Funcionalidades

- Buscar regalos por presupuesto y categoría.
- Explorar el catálogo de regalos.
- Guardar regalos favoritos sin repetirlos.
- Consultar los favoritos, su cantidad y valor total.
- Salir de la aplicación.

## Tecnologías utilizadas

- Python
- Git (para el versionamiento)

## Instalación

1. Tener Python 3.10 o superior y Git instalados.
2. Clonar el repositorio de GitHub.
3. Ingresar a la carpeta del proyecto.
4. Crear un entorno virtual:

   ```powershell
   python -m venv .venv
   ```

5. Activar el entorno virtual en PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

6. Instalar las dependencias, si el proyecto cuenta con un archivo `requirements.txt`:

   ```powershell
   python -m pip install -r requirements.txt
   ```

## Ejecución

Si el archivo principal se llama `main.py`, ejecutar:

```powershell
python main.py
```

## Versionamiento

Se propone utilizar la rama `main` para el código estable, la rama `develop` para integrar y probar los cambios, y las ramas `feature/` para trabajar en nuevas funcionalidades sin afectar el resto del código.

## Limitaciones

Los regalos favoritos se guardan temporalmente en memoria, por lo que se pierden al cerrar el programa. El catálogo está definido directamente en el código.

## Autor

Samuel Abril Prada