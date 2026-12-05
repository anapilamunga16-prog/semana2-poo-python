# Mi primer modelo orientado a objetos en Python

Tarea de la Semana 2 de la asignatura **Programación Orientada a Objetos**, Universidad Estatal Amazónica.

## Descripción

El programa representa un objeto del mundo real, un **libro de una biblioteca**, mediante la clase `Libro`.

| Elemento | Detalle |
|---|---|
| Clase | `Libro` |
| Atributos | `titulo`, `autor`, `anio_publicacion`, `paginas`, `disponible` |
| Métodos | `mostrar_informacion()`, `prestar()`, `devolver()`, `calcular_antiguedad()` |
| Objetos creados | `libro1` (*Cien años de soledad*) y `libro2` (*Huasipungo*) |

## Cómo ejecutarlo

Se necesita Python 3. Desde la carpeta del proyecto:

```
python libro.py
```

## Resultado esperado

El programa muestra los datos de los dos libros, presta y devuelve un libro (incluidos los casos en que no se puede hacer), calcula la antigüedad de cada libro y muestra el estado final.
