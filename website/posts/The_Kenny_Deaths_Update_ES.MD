![Header](/blog/images/The_Kenny_Deaths_Update_ES.webp){.header_image}
# La Actualización de las muertes de Kenny {.blog_entry_title}

Uf... Ha pasado un largo tiempo. Otra vez aquí siento que ya no tengo excusa: mi vida personal ya no me está permitiendo seguir con la API y entre formarme y buscar empleo no he tenido tiempo para el proyecto, y eso que considero la API como parte de mi búsqueda de empleo. Así que me he animado a retomarla, eso sí, con algunos pequeños cambios en el desarrollo.
{.blog_intro}

## Cambios en el desarrollo {.blog_title}

Lo que creo que más se va a notar es que de ahora en adelante el scrappeo de información de la serie se va a hacer de forma guiada con IA. Reconozco que era muy reacio a hacer algo así; siempre me he sentido muy orgulloso de hacer el scrappeo de forma manual, pero tras más de 1000 personajes y 300 episodios uno ya está cansado, por lo que me apoyaré en herramientas de IA para terminar la base de datos. Esto se ha aplicado ya desde esta actualización, donde las muertes de Kenny se han escrappeado con IA y después revisado manualmente. En este caso los endpoints de episodios y personajes sí se han actualizado manualmente debido a los pocos registros necesarios para ponerlos al día, aunque para scrappeos masivos sí me apoyaré en ella, siempre respetando las fuentes originales.

Confío en que este cambio me hará más ameno actualizar la API y terminarla lo antes posible.

El uso de IA se aplicará también para mejorar el estado de la API y su implementación —por ejemplo, ayudar al testeo de la API y su puesta en producción—, y seguramente le dé un repaso a la web de la API, por no decir que seguramente la rehaga entera. Esto no quiere decir que este proyecto sea *vibecodeado*, ni mucho menos, pero al final esta API tiene la finalidad de ayudarme a encontrar trabajo y esto es lo que demanda el mercado laboral ahora mismo, por lo que me toca adaptarme. Pero no os preocupéis: seguirá recibiendo todo el mimo y cariño que merece.

Ahora sí, los cambios de la actualización.

## Nuevo endpoint: Las muertes de Kenny {.blog_title}

Este endpoint es algo que ya tenía pensado, pero sabiendo que en la temporada 29 la muerte de Kenny ha vuelto a ser relevante para la trama de la serie he querido incluirlo ahora.

Se ha añadido la tabla `kenny_deaths` con **101 muertes verificadas** de Kenny a lo largo de la serie, incluyendo el episodio en el que ocurre, la descripción de la muerte, el personaje responsable (cuando aplica) y su imagen optimizada en WebP. Los nuevos endpoints disponibles son:

- **Listado completo** (con filtros opcionales `limit`, `compact`, `episode_id`, `killer_id` y `search`): [/api/kenny_deaths](/api/kenny_deaths)
- **Muerte por ID** (admite `metadata=true` para incluir el total de registros): [/api/kenny_deaths/1](/api/kenny_deaths/1)
- **Muerte aleatoria**: [/api/kenny_deaths/random](/api/kenny_deaths/random)
- **Imagen de la muerte** (en formato WebP, con parámetro `size=small|medium|large`): [/api/kenny_deaths/1/image](/api/kenny_deaths/1/image)

## Actualización de la base de datos {.blog_title}

### Nuevos episodios (Temporada 29) {.blog_subtitle}

Se han añadido los 5 episodios que faltaban de la temporada 29 junto con sus miniaturas:

- [BILLIONAIRE WEENIETOWN](/api/episodes/333) (T29E02)
- [You Like That On Your Face](/api/episodes/334) (T29E03)
- [Guinea Pig On A Stick](/api/episodes/335) (T29E04)
- [We Be Clubbin](/api/episodes/336) (T29E05)
- [City Endings](/api/episodes/337) (T29E06)

### Nuevos personajes {.blog_subtitle}

También se han añadido los 6 personajes que han debutado en esos episodios y que alfabéticamente llegan hasta la letra K:

- [4 News Reporter](/api/characters/1050)
- [Bullshit Cowboy](/api/characters/1051)
- [Chase Chadwick](/api/characters/1052)
- [Destiny](/api/characters/1053)
- [Dr Sandra Lee](/api/characters/1054)
- [Jasper](/api/characters/1055)

## Cambios a nivel interno de la API y organización {.blog_title}

- Se han organizado y marcado todos los tests (`unit`, `integration` y `e2e`) para seguir una metodología de desarrollo tipo TDD y Pair Programming, lo que permite revisar y verificar con seguridad cada cambio que haga una IA en la API.
- Se ha creado una GitHub Action (`.github/workflows/sync-railway-database.yml`) cuya finalidad es validar `init.sql` en PostgreSQL 18, guardar un backup previo y subir automáticamente la base de datos a producción en Railway al hacer merge en `master`, evitando discrepancias entre el repositorio y la API en producción.
- Se ha habilitado *hot-reload* en el contenedor Docker de desarrollo y un script con GIMP 3 (`scripts/generate_blog_thumbnail.py`) para generar automáticamente las portadas y miniaturas sociales del DevBlog.

## El futuro del desarrollo {.blog_title}

Como ya he dicho en el primer punto, parte del desarrollo pasará a ser asistido por IA y en la medida de lo posible seguiré intentando avanzar con el proyecto en mi tiempo libre, aunque va a seguir siendo un proceso largo. Aún no sé muy bien hacia dónde quiero llevar esta nueva dirección; reconozco que mi idea sería quitarme la base de datos de personajes lo antes posible para poder centrarme en mejoras de calidad de vida (QoL) y tal vez desarrollar proyectos derivados de esta API y más cosas que se me ocurran a futuro.

Más allá de seguir con la base de datos de personajes no sé muy bien qué haré de cara a la siguiente actualización, supongo que algo se me ocurrirá. Tengo claras algunas cosas que me gustaría tocar o mejorar y veré cómo poco a poco las voy desarrollando.

Nos vemos en la siguiente update, sea cuando sea que salga.
