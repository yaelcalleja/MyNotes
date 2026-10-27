---
tags:
  - keys
  - security
---

###### 💡 **Idea inicial:** 
Para que nuestro script [[03 - ☑️ Estado deseado y --check#💡 **Idea inicial **|realice los cambios dentro de producción (servidor)]] 
necesitamos que el runner, que es la máquina que ejecutará el script [[|Ansible]], pueda conectarse por ssh. Pero para logearte con ssh necesitarías escribir credenciales en tu script y ahí un problema de seguridad.

## 🔑 Llave y cerradura

>[!NOTE]
La mejor alternativa para este caso, es usar autenticación por llaves, es decir, que el servidor envíe la llave que se encuentra en su registro y tu en tu máquina firmas esa llave con la llave que tu tienes, si coinciden entoces procede a darte acceso.

#### La cerradura

- El servidor almacena en su interior la llave pública.
- Cada que necesitas autenticar, el servidor envía su llave y espera a recibir de regreso la firma de dicha llave.
- Una vez que recibe la firma, si es correcta permite entrar.
#### La llave

- Tu máquina almacena la llave privada, esa nunca viaja por internet
- Tu máquina que se quiere conectar, recibe la llave pública del servidor.
- Firma dicha llave con tu llave privada.
- Envía esa llave firmada al servidor
- Si coinciden da paso
#### ¿Dónde se almacenan?

Las llaves privadas y ocultas están en tu carpeta personal de usuario, dentro de un directorio oculto *".ssh"*

#### ¿Cómo se crean?

```Bash
ssh-keygen -t ed25519 -f ~/.ssh/pair_of_keys -C "Comentarios de las llaves" # Crea el par de llaves

ssh-copy-id -i ~/.ssh/pulbic_key.pub user@SERVER_IP # Instala la cerradura en el servidor

ssh -i ~/.ssh/private_key user@SERVER_IP # Entramos con la llave privada
```

#### IMPORTANTE

>[!WARNING]
>Puedes duplicar la llave pública y dejarla dónde sea, no compromete la seguridad (es solo una cerradura), pero la llave privada es **obligatorio** que se instalen solo en dónde quieres logearte, porque esa es la que abre el candado.

>[!NOTE]
>El servidor hace esto mismo cuando te conectas a el, te pregunta si confías en el y almacena su llave pública en tu máquina.