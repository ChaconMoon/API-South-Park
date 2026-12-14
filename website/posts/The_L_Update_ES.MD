![Header](/blog/images/The_L_Update_ES.webp){.header_image}
# La Actualización Leslie {.blog_entry_title}

Esta tal vez es la actualización que menos tiempo he tardado en hacer: solo un día. Y es que, gracias a la IA, parece que he conseguido automatizar más o menos el 80 % o 90 % del trabajo de web scraping, limitándome a revisar los registros (todos ellos verificados). Tengo que decir que donde más problemas he visto ha sido a la hora de gestionar las familias, ya que parece que no termina de entender que un personaje tenga integrantes en su familia, así que esa parte está hecha a mano. Tampoco ha cumplido con uno de los requisitos: los personajes de ficción reales que aparecen en la serie cuentan como estrellas invitadas, así que también he tenido que hacer esa parte yo. Aun así, puedo confirmar que el scrapeo es correcto y lo usaré de ahora en adelante para obtener los datos de los personajes. Tras más de 1000 personajes creo que me merezco un descansito; así podré centrarme en planificar y mejorar los endpoints, la interfaz y conseguir que, al fin, la API parezca un proyecto serio.
{.blog_intro}

## Añadidos a la API {.blog_title}

### Nuevos personajes y familias {.blog_subtitle}

- Añadidos **55** nuevos personajes, desde [Lady Gaga (/api/characters/1056)](/api/characters/1056) hasta [Luke Skywalker (/api/characters/1109)](/api/characters/1109), además de [Airport Girl ("Mysterion Rises") (/api/characters/1110)](/api/characters/1110).
- Añadidas **6** nuevas familias: [The Meyers (/api/families/93)](/api/families/93), [The Cotners (/api/families/94)](/api/families/94), [The Triscottis (/api/families/95)](/api/families/95), [The Griffins (/api/families/96)](/api/families/96), [The Paxtons (/api/families/97)](/api/families/97) y [Skywalker-Solo Family (/api/families/98)](/api/families/98).
- **Nota:** [Laughing Baby (/api/characters/1065)](/api/characters/1065) tiene la edad fijada en `2` (acorde a su aparición en la serie).
- **Nota:** [Skywalker-Solo Family (/api/families/98)](/api/families/98) usa temporalmente la imagen placeholder (`No_Family_Placeholder.png`) porque **Kylo Ren** y **Luke Skywalker** no aparecen juntos en la serie.
- **Nota:** [The Cotners (/api/families/94)](/api/families/94), [The Triscottis (/api/families/95)](/api/families/95) y [The Paxtons (/api/families/97)](/api/families/97) recibirán el resto de sus familiares en la próxima **Actualización M**.

## Arreglo de errores {.blog_title}

- Corregido un fallo en el iframe de Episodios de la web principal donde las imágenes podían cortarse en producción antes de terminar de cargar.

## Despedida {.blog_title}

Esta actualización ha sido sencilla, pero me ha servido para probar lo potente que puede llegar a ser el scrapeo usando IA; yo mismo estoy sorprendido de lo bien que me lo he montado. Ahora llega la actualización tocha, la M Update: todos los personajes que sean Mr. (alguien) o Mrs. (alguien), que son la inmensa mayoría de los adultos de la serie. Por eso tenía miedo de llegar a este punto, pero creo que podré hacer el scrapeo de forma sencilla, aunque revisar ciento y pico registros va a ser una tarea muy chunga. Aviso.

Pero en fin, reconozco que me encuentro muy motivado para trabajar en esto, seguir dándole caña y explotar todo el potencial que tiene. Puedo decir sin temor que tengo, con diferencia, la API de South Park más grande de internet y seguirá mejorando a futuro. Creo que ya llevo la mitad de la versión 1.0, aunque aún no tengo claro cómo voy a hostear la API; tengo mis ideas, pero de momento con Railway tiro de sobra (aunque si consigo poder subirla a Vercel sería genial).

Nos vemos en la actualización M (Mujeres y Maromos).