# Descripción

Este programa utiliza la herramienta ply.lex para crear un analizador léxico, el cual reconoce todos
los tokens necesarios para clasificar la información del archivo .xml, es decir, es capaz de
reconocer las etiquetas del archivo. Adicionalmente, se utiliza la herramienta ply.yacc como analizador 
sintactico, el cual descompone en conjunto con el lexer la entrada en elementos indivisibles los cuales denominamos 
tokens y analiza si en estructura el orden se cumple para los elementos analizados. En resumen, el programa recorrerá todo el 
archivo y mostrará como salida un mensaje de error en parser_out si hay un fallo en el archivo de entrada, de no ser asi entonces no muestra nada 
y finaliza su ejecucución. Además, se imprimen en terminal (que puede ser redireccionado a un archivo, como se explica más adelante), los diccionarios y las listas que 
son creadas por el parser para luego usarlas para hacer la página.

El programa está sujeto a cambios de diseño en el futuro.

# Manual de usuario

Debe contar con Python3 instalado en su computadora. El código consta de dos partes:

    lexer.py
    parser_1.py

Dentro de parser se llaman del lexer toda la lista de tokens previamente definidos y en el mismo código se ubica la gramática correspondiente.

Para correr el programa, abra una terminal en el mismo directorio en el cual se encuentra
el programa y digite el siguiente comando:

python3 parser_1.py 

Esto ayuda a que el programa no tenga problemas encontrando el archivo .xml, ya que se está
usando una dirección relativa. Además, el output se mandaría a un archivo para su fáci visualización.
Si desea mandar el output a un archivo para mejor lectura, ejecute el siguiente comando.

python3 parser_1.py > parser_structs.txt 

Créditos
Camila Fariñas Ortega
Marcelo Picado Leiva
