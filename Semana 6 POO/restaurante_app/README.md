🍽️ SISTEMA DE GESTIÓN PARA RESTAURANTE 🍽️
 
👨‍🎓 Estudiante: María Fernanda Alcívar Carrillo 
📚 Asignatura: Programacion Orientada a Objetos POO 
 
📝 DESCRIPCIÓN DEL SISTEMA
 
Este programa ha sido desarrollado en Python para gestionar los productos de un restaurante. Permite crear objetos de tipo Platillo y Bebida, guardarlos en una lista y mostrar toda la información organizada en pantalla. También permite modificar precios validando que no sean negativos.
 

📂 ESTRUCTURA DEL PROYECTO
 
El proyecto está organizado en carpetas para mantener todo en orden:
 
📁 restaurante_app/
│
├─ 📁 modelos/
│  ├─ 📄  __init__.py 
│  ├─ 📄  producto.py 
│  ├─ 📄  platillo.py 
│  └─ 📄  bebida.py 
│
├─ 📁 servicios/
│  ├─ 📄  __init__.py 
│  └─ 📄  restaurante.py 
│
├─ 📄  main.py 
└─ 📄  README.md 
 
 
 
👨‍👩‍👧‍👦 RELACIÓN DE HERENCIA
 
 Se creó una clase principal llamada 📦 Producto que tiene lo que comparten todos los productos:  nombre ,  precio  y  disponibilidad .
​
 Las clases 🍽️ Platillo y 🥤 Bebida heredan todo lo que tiene Producto y solo agregan sus propios datos nuevos.
​
 Esto sirve para no escribir el mismo código varias veces y mantener el orden.
 
 
 
🔒 ATRIBUTO ENCAPSULADO
 
 Se protegió el atributo  __precio  usando dos guiones bajos.
​
 Esto significa que no se puede cambiar directamente desde afuera.
​
 Para ver el precio se usa  obtener_precio()  y para cambiarlo se usa  cambiar_precio() .
​
El programa revisa que el precio nuevo sea mayor a cero.
 
 
 
🎭 MÉTODO PARA DEMOSTRAR POLIMORFISMO
 
 Se utilizó el método  mostrar_informacion()  en las tres clases.
​
 Aunque el nombre es el mismo, hace cosas diferentes:
​
 En 🍽️ Platillo muestra: Tipo de comida y tiempo de preparación.
​
 En 🥤 Bebida muestra: Tamaño y si tiene alcohol.
​
 Esto demuestra que un mismo nombre puede comportarse de distinta forma.
 
 
 
💭 REFLEXIÓN
 
Aplicar estos principios es muy importante para hacer trabajos bien hechos. La Programación Orientada a Objetos nos ayuda a organizar el código, entenderlo mejor y corregir errores más fácil. Saber usar herencia y encapsulamiento hace que el programa sea más profesional y fácil de mejorar después.
 
 
 
✅ RESULTADO ESPERADO
 
Al ejecutar el programa, en la consola debe aparecer así:
Precio actualizado correctamente.
 
========================================
                MENU                   
          El Saborcito
========================================
PLATILLO: Nombre:Hamburguesa | Precio: $6.5 | Tipo: Comida Rápida | Tiempo: 10 min
PLATILLO: Nombre:Ensalada César | Precio: $4.5 | Tipo: Vegetariano | Tiempo: 5 min
BEBIDA: Nombre: Gaseosa | Precio: $1.25 | Tamaño: 500ml | Alcohol: False
BEBIDA: Nombre: Cerveza | Precio: $2.5 | Tamaño: 330ml | Alcohol: True
========================================