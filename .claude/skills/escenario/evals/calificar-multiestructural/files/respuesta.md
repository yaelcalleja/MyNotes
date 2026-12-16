Objetivo: asg-health-checks

Escenario: Tu ASG detrás de un ALB muestra 3 instancias healthy, pero el ALB devuelve 502 desde hace una hora porque la app se colgó en las tres. El ASG no reemplaza ninguna. ¿Por qué y qué cambias? Justifica y di qué descartaste.

Respuesta del alumno:
"El ASG usa health checks y el ALB también tiene health checks. Los de EC2 revisan la instancia y los del ELB revisan la app en el puerto. Hay que revisar los health checks y quizá aumentar el grace period. También podría poner una alarma de CloudWatch."
