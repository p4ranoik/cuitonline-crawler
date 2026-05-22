# INSTALACIÓN

Crear `venv` y bajar dependencias 

~~~sh
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requeriments.txt
~~~


# EJECUCIÓN 

Abrir consola y ejecutar:

~~~sh
    pyhon3 script.py
~~~

Luego de la ejecución, se generará el archivo `personas.csv`.

En caso de querer cambiar DNI inicial y cantidad de iteraciones, modificar los siguientes parámetros del script:

~~~python
    FIRST_DOCUMENT_NUMBER = 30000000 
    DOCUMENT_NUMBER_QUANTITY = 100
~~~
