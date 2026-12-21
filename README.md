# Quitapy

Quitapy es un lanzador interactivo de programas desarrollados en Python. Permite seleccionar y ejecutar diferentes herramientas desde una única interfaz de terminal.

## Tecnologías

- Python 3.10+
- `argparse`
- `importlib`
- `pip`
- `setuptools`

> Utiliza exclusivamente la biblioteca estándar de Python. No requiere dependencias externas de terceros.

## Requisitos previos

- Python 3.10 o superior.
- Git.

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/braiandevcode/quitapy.git
cd quitapy
```

### 2. Crear y activar un entorno virtual

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar Quitapy

Con el entorno virtual activado, ejecutar:

```bash
python -m pip install -e .
```

> **Importante:** Mantén el entorno virtual activado para utilizar el comando `quitapy`. Esto permite mantener la instalación aislada del Python global del sistema.

## Uso

Con el entorno virtual activado, ejecutar:

```bash
quitapy
```

El lanzador mostrará un menú interactivo con los programas disponibles. Selecciona el programa deseado y sigue las instrucciones que aparecerán en pantalla.

## Programas disponibles

| Programa | Descripción |
| :--- | :--- |
| `ipv4ToDecimal` | Valida una dirección IPv4 y la convierte a su representación decimal. |

## Desarrollo

Para agregar nuevos programas, incorpora su directorio dentro de `programas/` y define una función `main()` como punto de entrada.

Consulta el código fuente para conocer la estructura y el mecanismo de ejecución.

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta el archivo `LICENSE` para conocer sus condiciones.
