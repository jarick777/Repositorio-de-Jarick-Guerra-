# SOFTWARE: JUEGO DEL AHORCADO

**Integrante:** Jarick Guerra  
**Fecha:** 13 de diciembre de 2026

VIDEO EXPLICATIVO: https://drive.google.com/file/d/12OGtxV8BpxAxjQP29WJ352H1w2zD54nO/view?usp=sharing

### Introducción

En este apartado se detallan los objetivos, la estructura y las funcionalidades del software seleccionado para el proyecto: el Juego del Ahorcado.

### Objetivos del sistema

Desarrollar un software que permita aplicar los conocimientos básicos de programación en Python, comenzando desde cero. Para ello, se utilizan conceptos como operadores lógicos y comparativos, algoritmos, variables, bucles, condicionales y comentarios. El Juego del Ahorcado fue seleccionado como proyecto para poner en práctica estos conocimientos.

### Descripción del problema

El problema que se busca resolver consiste en permitir que el usuario interactúe con el software mediante el ingreso de letras. El programa debe procesar cada entrada, comprobar si corresponde a la palabra secreta y controlar el avance del juego hasta alcanzar uno de los resultados posibles: ganar o perder.

### Descripción de funcionalidades

El software inicia mostrando un título de bienvenida. Posteriormente, utiliza variables internas para almacenar la palabra secreta, el número de intentos disponibles y las letras ingresadas por el usuario.

Mediante un bucle `while`, el programa permite que el usuario ingrese letras y comprueba si estas forman parte de la palabra secreta. Cuando la letra ingresada es correcta, se muestra el avance del juego; cuando es incorrecta, se resta un intento disponible.

Para realizar estas comprobaciones se utilizan estructuras condicionales `if` y `else`, acompañadas de instrucciones `print` para mostrar los mensajes correspondientes.

Finalmente, el programa verifica si el usuario ha adivinado todas las letras de la palabra secreta. En caso de lograrlo, muestra el mensaje **«¡Ganaste!»** y utiliza `break` para finalizar el bucle. Por otro lado, si los intentos se agotan antes de completar la palabra, muestra el mensaje **«¡Perdiste!»** y termina el juego.

De esta manera, el software cuenta con dos posibles resultados: ganar al descubrir la palabra secreta o perder al quedarse sin intentos disponibles.

