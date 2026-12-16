---
tags:
  - supply-chain
  - security
  - third-part-software
aliases:
  - supply chain
creada: 2026-11-21
cerrada: 2026-11-26
---
##### 💡Idea inicial
Ya tienes tus [[09 - Secretos y permisos|secrets]] protegidos, pero ahora tienes otro vector de ataque: la *supply chain*. No olvidemos que para ciertas herramientas de análisis [[07 - Continuous Integration (CI)|CI]] y dependencias de nuestro código, usamos software de terceros. Estos se pueden ver comprometidos y afectar nuestro repo completo.

## **Tags** vs **hash**

Ahora retomemos un concepto de la [[01 - GitHub Branches and Commits|primera lección]] sobre [[01 - GitHub Branches and Commits#**Commits **|commits]];
 - Si hacemos memoria un commit es un hash de tu proyecto (una foto) en el estado actual.
 - Si hay cambios, el hash cambia e indica que no es el mismo commit anterior. 
 - Además, apunta al commit anterior y por eso puede llevar un historial

Y abordando la [[01 - GitHub Branches and Commits#**Branches **|branch]]:
- Lo que hace es apuntar al último commit por medio del nombre de tu branch 

### Tags

> Además de las *branches* existen otros punteros: los **tags**.

Dichos **tags** lo que le permiten al dueño del repositorio es:
- Apuntar a un commit específico sin interpretarse como branch específicamente.
- Mover dicha **tag** a complacencia. (No se te informa del cambio, cuando cambia solo se vuelve a instalar la nueva versión en cada `run` )

Eso nos da la capacidad de traer un punto específico del proyecto que no sea la branch default. Es así es que se usan las versiones, son simples **tags** que indican que versión de lanzamiento estás jalando a tu repo.

Pero eso es lo que lo hace peligroso, cuando usamos:
```YAML
- uses: actions/checkout@v5
```

>[!WARNING] Confianza ciega
>Estamos confiando que dicho **tag** sea de confianza y que si se mueve de versión, este **nuevo código es de confianza**.

> OJO: Esto mismo pasa con las librería de python en su requirements.txt, cuando indicamos "libreria">=2.0, hacemos exactamente lo mismo.

### Hash

>Ahí es dónde comienza a tener sentido usar los **hash** que tienen los commits, estos no se mueven, siempre apuntan al mismo commit en *HEAD*

Si la tag se mueve, el hash sigue dónde mismo.
Para obtener el hash:

```bash
git ls-remote --tags https://github.com/actions/checkout v5.0.0
# si aparece una línea terminada en ^{}, ese es el hash del commit
```
## Zero trust

Confiar en lo que dice el autor sobre un tag, es dar confianza a ciegas y viola el principio de Zero Trust **"never trust, always check"**.

- Por ello usaremos en nuestros pipelines **siempre el hash sobre el tag**.
- Usaremos lo mismo para nuestras librerías de código.

>[!WARNING] tj-actions case (2025)
>Esto no es solo advertencias al aire, en marzo de 2025 alguien comprometio la acción `tj-actions/changed-files` que era usada en miles de repos y reescribió sus etiquetas de versión para que apuntaran a un commit que volcaba secretos del runner en los logs, si usabas la tag ejecutabas ese código.

## Dependabot y **parches de seguridad**

Ahora, si nunca mueves tus librerías de versión, corres el riesgo de exponerte a un CVE conocido y peligroso sin el parche de seguridad que lo corrije.

Para eso tenemos un aliado; ***"Dependabot"*.**

> ***Dependabot*** lo que en realidad hace es: revisar si el hash de tus dependencias cambiaron y abrir un PR para cambiarlo.

Al hacer un PR pasa por tu CI y tu revisión, por lo que no llega a impactar a menos que lo apruebes.

>[!TIP] Para activarlo
>En tu carpeta de workflows (.github/workflows/dependabot.yml), se coloca un [[YAML]] con la siguiente síntaxis
>

```YAML
version: 2
updates:
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
```