###### 💡 **Idea inicial:** 
En el pipeline que diseñaremos, en la fase de CI buscaremos que nuestro script de IaC sea evaluado para despliegue y después, en el [[02 - 🫱🏼‍🫲🏿 Merge y pull request#🔄 Merge|merge]], se realice la ejecución de dicho script directamente hacia nuestra infraestructura (CD) por medio de [[04 - 🔐 Candado y llave (Public keys and Private keys)|ssh]].


>[!NOTE]
>>- Pero eso significa que nuestro despliegue no necesariamente va a ejecutar un script nuevo por despliegue, eso sería poco práctico.
>> - En su lugar, va a ejecutar ese mismo script una vez más por cada despligue.

Pero eso sería simple si ejecutar ese script no realiza cambios directamente, pero en la práctica ejecutar ordenes directamente una y otra vez puede romper todo.
Entonces ¿Cómo podemos incorporar dichos cambios de forma segura?
## 🃏 Orden vs Idempotencia (--check)

- En programación usualmente le decimos que debe hacer y como hacerlo a nuestro software.
- En este caso queremos que el software haga una comprobación y actue sin que tu le digas exactamente como, eso es idempotencia.

Para cumplir con esa necesidad existen dos caminos:
#### La orden

- En este escenario, le decimos a nuestro script qué debe hacer y el script lo hace por nosotros;

```yaml
apt-get install nginx
```

- Aquí el script ejecuta el cambio  y devuelve un `changed`, es decir, cambié algo.

#### El estado

- En este escenario le indicas que necesitas que esté presente el cambio, el script mismo se encargará de verificar que esté presente y en caso de no estarlo, te informará (CI).

```YAML
state: present
```

- Por lo que si está presente retorna un `ok`.
- Pero si no está presente entonces detiene la ejecución y retorna `changed`, para que lo evalues.

## 🔁 La excepción (--diff)

- Habrá ocasiones donde deseas que cuando no exista la condición que le indicaste, quieres que se detenga y te permita analizar (CI).
- Cuando el script no pasa con ok y se detien para verificar los cambios, entra el flag `--diff`.
- Este muestra dónde cambiarían las líneas de código en main para su incorporación y si deseas aceptarlo en producción.

###### Finalmente el ejemplo de como se ve el comando:

```Bash
ansible-playbook example.yml --check --diff
```