
# ============================================================
# NOVELA VISUAL - TEC DE TEZIUTLAN
# CAPITULO 1: PRIMEROS DIAS
# ============================================================


# ============================================================
# FONDOS
# ============================================================

image fondo_aula = Transform(
    "images/Fondo_Aula.jpeg",
    xysize=(config.screen_width, config.screen_height)
)

image fondo_afuera = Transform(
    "images/Fondo_Afuera_Del_salon.jpeg",
    xysize=(config.screen_width, config.screen_height)
)

image fondo_nublado = Transform(
    "images/Fondo_Salon_dia_nublado.jpeg",
    xysize=(config.screen_width, config.screen_height)
)

image fondo_pasto = Transform(
    "images/Fondo_Pasto.jpeg",
    zoom=1.2,
    xalign=0.5,
    yalign=0.5
)


# ============================================================
# POSICIONES DE LOS PERSONAJES
# ============================================================

transform lalo_posicion:
    zoom 0.55
    xalign 0.85
    yalign 1.0
    yoffset 0

transform emi_posicion:
    zoom 0.40
    xalign 0.85
    yalign 1.0
    yoffset 0

# Posiciones para cuando aparecen juntos

transform lalo_izquierda:
    zoom 0.55
    xalign 0.25
    yalign 1.0
    yoffset 0

transform emi_derecha:
    zoom 0.40
    xalign 0.78
    yalign 1.0
    yoffset 0


# ============================================================
# SPRITES DE LALO
# ============================================================

image lalo neutral = "images/Lalo_neutral.png"
image lalo saludando = "images/Lalo_saludando.png"
image lalo sonrojado = "images/Lalo_sonrrojado.png"
image lalo nervioso = "images/Lalo_nervioso.png"
image lalo enojado = "images/Lalo_enojado.png"


# ============================================================
# SPRITES DE EMI
# ============================================================

image emi normal = "images/Emi_Normal.png"
image emi saludo = "images/Emi_saludo.png"
image emi sonrojo = "images/Emi_Sonrojo.png"
image emi disgusto = "images/Emi_Disgusto.png"
image emi nuca = "images/Emi_Mano_En_la_nuca.png"
image emi ojos_cerrados = "images/Emi_Ojos_cerrados.png"
image emi pensativo = "images/Emi_Pensativo.png"


# ============================================================
# PERSONAJES
# ============================================================

define n = Character(None)
define lalo = Character("Eduardo")
define emi = Character("Emiliano")
define profe = Character("Profesor/a")
define p = Character("[player_name]")


# ============================================================
# VARIABLES
# ============================================================

default player_name = "Alex"
default pronombres = "elle"

default lalo_points = 0
default emi_points = 0

default monedas = 0
default inventario = {}

default dia_actual = "Lunes"
default hora_actual = "9:00"


# ============================================================
# PANEL DE AFECTO
# ============================================================

screen panel_afecto():

    frame:
        xalign 0.98
        yalign 0.02
        padding (15, 10)
        background "#202033CC"

        vbox:
            spacing 6

            text "♡ AFECTO" size 20 color "#FFFFFF" bold True

            text "Eduardo (Lalo): [lalo_points] ♡" size 16 color "#FFFFFF"

            text "Emi: [emi_points] ♡" size 16 color "#FFFFFF"


# ============================================================
# INICIO DEL JUEGO
# ============================================================

label start:

    $ dia_actual = "Lunes"
    $ hora_actual = "9:00"

    show screen panel_afecto

    scene fondo_afuera
    with fade

    n "Eres estudiante de nuevo ingreso en el Tec de Teziutlán."

    $ player_name = renpy.input(
        "¿Cómo te llamas?",
        default="Alex"
    ).strip()

    if player_name == "":
        $ player_name = "Alex"

    n "¿Cuáles son tus pronombres?"

    menu:
        "Ella":
            $ pronombres = "ella"

        "Él":
            $ pronombres = "él"

        "Elle":
            $ pronombres = "elle"


    # --------------------------------------------------------
    # PRIMER ENCUENTRO CON LALO
    # --------------------------------------------------------

    n "Al buscar tu salón, terminas topándote con otro estudiante."

    show lalo neutral at lalo_posicion
    with dissolve

    p "Perdón, no te vi."

    lalo "No te preocupes, ¿eres de nuevo ingreso? Veo que llevas tu retícula en mano."

    n "Es cierto, no la guardaste al entrar al plantel."

    p "Sip, soy de nuevo ingreso, me llamo [player_name]."

    show lalo saludando at lalo_posicion

    lalo "Un gusto, mi nombre es Eduardo, pero dime Lalo si quieres."

    lalo "¿Ocupas algo?"

    menu:

        "Sí, no encuentro mi salón, ¿sabes dónde está?":

            p "Sí, no encuentro mi salón, ¿sabes dónde está?"

            p "Busco el salón E204."

            lalo "Ah, sí, a veces tengo clases ahí. Si quieres te llevo."

            p "¡Muchas gracias! Me ayudarías bastante."

            n "Lalo te acompañó al salón."

        "No, gracias, estoy bien.":

            p "No, gracias, estoy bien."

            lalo "Está bien, ¡mucha suerte!"

            p "Gracias, igualmente. ¡Nos vemos!"

            hide lalo

            n "Decidiste pedir ayuda a un prefecto."

            n "Te indicó en qué edificio se encontraba tu salón, así que ahora debías buscarlo por tu cuenta."


    # --------------------------------------------------------
    # LLEGADA AL SALON
    # --------------------------------------------------------

    scene fondo_aula
    with fade

    n "Tomas asiento en una mesa vacía y esperas a que llegue el profesor."

    show emi normal at emi_posicion
    with dissolve

    emi "Um... hola, ¿este asiento está ocupado?"

    n "Levantas la mirada y ves a un muchacho frente a ti."

    emi "Nono, perdón, tú. Es que no hay lugares libres, ¿te puedo acompañar?"

    menu:

        "Claro, siéntate.":

            p "Claro, siéntate. También soy nuevx, jaja."

            show emi nuca at emi_posicion

            emi "¡Uf! ¡Qué bueno! >_< Yo soy Emiliano, o me puedes decir Emi si gustas. Vengo de Teteles."

            p "Yo soy [player_name]."

            emi "¡Espero que nos llevemos bien!"

            emi "Oye, por cierto, te vi en la entrada. ¿Ya conociste a Lalo?"

            emi "Ese we conoce todo del Tec. Me ayudó a encontrar el WiFi de la cafetería el día de inscripción."

            n "Ya no estabas solx. Emi te cuenta lo ocurrido durante su inscripción y el trayecto de Teteles al Tec."

        "No, quiero este lugar para mi mochila.":

            p "No, quiero este lugar para mi mochila."

            show emi disgusto at emi_posicion

            emi "Ah, está bien."


    # --------------------------------------------------------
    # PRIMERA CLASE
    # --------------------------------------------------------

    hide emi

    n "El profesor llega al salón y Emi deja de hablar."

    profe "Buenos días, jóvenes. Bienvenidos a su primera clase."

    profe "Hoy hablaremos sobre la materia, sus unidades y las faltas."

    n "El profesor comienza a explicar los temas que verán durante el semestre."

    n "Después de un rato, termina la clase y llega la hora del recreo."


    # --------------------------------------------------------
    # INVITACION DE EMI
    # --------------------------------------------------------

    show emi normal at emi_posicion
    with dissolve

    emi "Oye, [player_name], ¿vas a la cafetería? ¿No quieres ir conmigo?"

    menu:

        "Sí, vamos, quiero ver qué encontramos para comer.":

            $ emi_points += 2

            p "Sí, vamos, quiero ver qué encontramos para comer."

            jump cafeteria_lunes

        "No, voy a explorar el Tec solx.":

            p "No, voy a explorar el Tec solx."

            emi "Va, no hay pex, nos vemos después de recreo ^^"

            hide emi

            jump explorar_lunes


# ============================================================
# RUTA DE CAFETERIA - LUNES
# ============================================================

label cafeteria_lunes:

    scene fondo_afuera
    with fade

    n "Fuiste con Emi a la cafetería durante el recreo."

    n "Volviste a tu salón y tomaste tu mismo lugar. Pero Emi no regresaba."

    n "A los dos minutos entró corriendo, todo agitado, con una bolsa de Chidas en la mano XD"

    show emi normal at emi_posicion
    with dissolve

    emi "¡Llegué! Es que la fila de la cafetería no avanzaba."

    emi "¿Viste? Nos tocó juntos otra vez. Eso ya es destino de compañeros de salón."

    n "Entró un nuevo profesor, se presentó y empezó a hablar de la materia."

    n "También explicó que habría trabajos en equipo y una actividad en parejas para la próxima clase."

    profe "Para que no estén solos, van a trabajar en parejas. Vayan eligiendo con quién van a trabajar, porque esto va a contar para su calificación."

    n "Todos empezaron a voltear a verse."

    n "Emi te miró con cara de: «Pus nosotros dos no?»"

    show emi nuca at emi_posicion

    emi "Oye [player_name]... ¿quieres que seamos equipo? Yo soy bueno buscando información, pero se me van las fechas de entrega. Tú me recuerdas y yo te ayudo con lo demás, va?"

    menu:

        "Sí, seamos equipo.":

            $ emi_points += 2

            p "Sí, seamos equipo. Así ya no andamos perdidos solos."

            show emi saludo at emi_posicion

            emi "Oke! Ya somos equipo."

            emi "Para trabajar, ¿tienes WiFi del Tec? El de la cafetería es el que mejor agarra."

            p "Oh sí! Deja me conecto."

            n "Mientras te conectabas al WiFi, Emi saca un libro de su mochila y te lo pone enfrente."

            n "Estaba todo mayugado, se notaba que lo había leído mucho."

            show emi pensativo at emi_posicion

            emi "Este libro se llama Journey to the West. Es mi novela china favorita."

            emi "Mi personaje favorito es Sun Wukong, un mono nacido de una piedra mágica."

            emi "Por sus imprudencias terminó encerrado en una montaña y años después fue liberado para proteger a un monje."

            p "¿Wukong? ¿Ese no se había basado Akira Toriyama para hacer Dragon Ball?"

            show emi sonrojo at emi_posicion

            emi "Ese mero, lo leeo desde la secu jajak. Sí quieres te lo presto."

            menu:

                "Sí, prestamelo suena chido.":

                    p "SÍ prestame lo, suena chido."

                    emi "Vavava pero lo cuidas oke?"

                    n "Guardaste el libro en tu mochila y siguieron con el trabajo."

                "Mejor luego, primero tenemos que trabajar.":

                    p "Mejor luego, primero debemos terminar el trabajo, sí no el profe nos va a regañar."

                    emi "OH tienes razón, tú sí eres responsable."

                    n "Siguieron con el trabajo."

        "Mejor lo pienso y te aviso.":

            p "Mejor lo pienso y te digo."

            emi "Oh, sí, no te preocupes [player_name]."


    # --------------------------------------------------------
    # FINAL DEL LUNES
    # --------------------------------------------------------

    hide emi

    n "Terminaron las clases y era hora de irse."

    n "Emi se puso la sudadera porque hacía frío en Aire Libre y se despidió de ti."

    n "Te despediste de Emi y caminaste hacia la salida."

    show lalo saludando at lalo_posicion
    with dissolve

    n "Lalo te vio de lejos y te hizo una señal de despedida."

    hide lalo

    n "Y así terminó tu primer día en el Tec de Teziutlán."

    jump segundo_dia


# ============================================================
# RUTA DE EXPLORACION - LUNES
# ============================================================

label explorar_lunes:

    # Continuación de esta ruta pendiente.

    jump segundo_dia


# ============================================================
# SEGUNDO DIA
# ============================================================

label segundo_dia:

    $ dia_actual = "Martes"
    $ hora_actual = "7:00"

    scene fondo_afuera
    with fade

    n "Es tu segundo día en el Tec, ya estabas en camino a la parada de las combis en el centro."

    n "Al llegar a la parada te encuentras con Lalo, no sabías que también esperaba la combi aquí."

    show lalo saludando at lalo_posicion
    with dissolve

    lalo "Buenos días [player_name], ¿también tomas la combi aquí?"

    p "Sip, no sabía que tú también."

    lalo "Está bien, ¿cómo te fue ayer en tu primer día en el Tec?"

    p "Supongo que bien, pasé el resto de clases con Emi, y de paso me recomendó un libro, supuestamente es en el que se inspiraron para crear a Dragon Ball."

    lalo "Interesante, la carrera de Animación Digital debe ser interesante, he visto un grupo de chicos que son de animación, podrían caerte bien jaja."

    p "Eso espero."

    n "Minutos después llegó una combi al Tec, aunque tuviste que pelear por conseguir un lugar junto con Lalo."

    n "Ambos se fueron juntos platicando un poco más sobre sus carreras, el porqué escogieron esas ingenierías, etc..."


    # --------------------------------------------------------
    # LLEGADA AL TEC
    # --------------------------------------------------------

    scene fondo_afuera
    with fade

    n "Al llegar al Tec te encontraste con Emi buscando su retícula para que el poli lo deje pasar, al verte te saludó."

    show emi saludo at emi_derecha
    with dissolve

    show lalo neutral at lalo_izquierda
    with dissolve

    emi "Ay, hola [player_name], buenos días."

    p "Hola Emi :3"

    lalo "Buenos días Emi, ¿cómo te sientes?"

    emi "Me siento bien, aunque adormilado por el camino."

    n "Lalo y Emi se pusieron a platicar un poco mientras tú buscabas tu retícula también."

    n "Entraron a las instalaciones y te despediste de Lalo."

    show lalo saludando at lalo_izquierda

    lalo "Hasta luego [player_name], ¿nos vemos al rato?"

    jump decision_receso_martes


# ============================================================
# DECISION DEL RECESO - MARTES
# ============================================================

label decision_receso_martes:

    menu:

        "Sip, nos vemos en el receso":

            $ lalo_points += 2

            p "Te veo en un rato Emi, voy a buscar a Lalo."

            n "Emi dijo que estaba bien y se veían en el salón al terminar el receso, pero algo en su tono sonaba «raro»."

            jump ruta_lalo_martes


        "No lo sé, pensaba estar con Emi hoy":

            p "No lo sé, pensaba estar con Emi hoy."

            lalo "Ah, está bien, entonces nos vemos en otro momento, bye Emi."

            emi "Bye Lalo, buen día, vamos [player_name], o vamos a llegar tarde a clase."

            hide lalo

            n "Emi y tú se fueron a tomar sus clases con normalidad."

            n "Llegó un nuevo maestro y todo siguió hasta el receso."

            jump ruta_emi_martes


# ============================================================
# RUTA DE LALO - MARTES
# ============================================================

label ruta_lalo_martes:

    scene fondo_afuera
    with fade

    n "Llegó el receso y te encontraste con Lalo fuera del edificio E."

    n "Ambos se fueron a la cafetería a buscar un lugar para sentarse."

    show lalo neutral at lalo_posicion
    with dissolve

    lalo "Qué bueno que ahorita no hay tanta gente, ¿te vas a comprar algo [player_name]?"

    menu:

        "Unos tacos":

            p "Unos tacos."

        "Una torta":

            p "Una torta."

        "Una maruchan":

            p "Una maruchan."

        "Unas galletas":

            p "Unas galletas."


    lalo "Está bien, acá yo veré qué me compro."

    n "Un rato después se dispusieron a comer lo que compraron."

    n "Estabas pasando un buen rato con Lalo, pero no podías evitar pensar en qué estaría haciendo Emi ahora mismo."

    n "Al parecer tus expresiones llamaron la atención de Lalo."

    lalo "¿Estás bien [player_name]?"

    p "Sí, solo estaba pensando en Emi."

    lalo "¿Por? ¿Pasa algo?"

    p "No, nada, solo pienso en qué podrá estar haciendo ahorita en el receso."

    lalo "Quiero creer que debe estar bien, debe de estar con alguien más de tu salón."

    lalo "Si quieres la próxima lo invitamos a comer con nosotros en el receso, o algún día que podamos salir los tres."

    p "Eso suena bien, gracias Lalo."

    n "No sonaba mal esa idea, podrían ir al tianguis si sus horarios se los permitían."

    n "Acabando el receso te despediste de Lalo, quien te acompañó al edificio E de nuevo."

    hide lalo

    scene fondo_aula
    with fade

    n "Volviste a tu lugar de siempre. Emi ya estaba ahí haciendo dibujos."

    show emi normal at emi_posicion
    with dissolve

    n "Tú y Emi volvieron a hacer pareja para una nueva tarea, es un buen compañero, algo gracioso también."

    n "Las clases se terminaron otra vez, esta vez Emi iba al centro a hacer un mandado, por lo tanto iba a acompañarte."

    jump encuentro_tres_martes


# ============================================================
# RUTA DE EMI - MARTES
# ============================================================

label ruta_emi_martes:

    scene fondo_afuera
    with fade

    show emi normal at emi_posicion
    with dissolve

    emi "[player_name], vamos a la cafetería de una vez, la fila de los tacos se hace eterna a esta hora."

    p "No sabía que vendían tacos."

    n "Se apuraron a llegar a la cafetería y buscaron una mesa disponible, casi todo el lugar estaba lleno, pero lograron apartar una mesa al fondo."

    emi "Uff, justo a tiempo. Si tardamos dos minutos más nos toca comer parados con los perros del Tec."

    emi "¿Qué vas a pedir [player_name]? Yo invito hoy, para compensar que ayer te andaba dejando sin pareja de equipo por andar buscando mis Chidas."

    menu:

        "Unos tacos":

            p "Unos tacos."

        "Una torta":

            p "Una torta."

        "Una maruchan":

            p "Una maruchan."

        "Unas galletas":

            p "Unas galletas."


    emi "Va, deja voy a formarme antes de que llegue la manada de Turismo, ahorita vengo."

    n "Emi regresó con la comida y se sentaron."

    n "Mientras comían, sacó su libreta de dibujo y empezó a hacer unos bocetos rápidos mientras platicaban."

    emi "Oye [player_name], ¿ya viste lo que encargaron de la materia de Diseño en Moodle? La neta está medio pesado, pero contigo de equipo siento que sí la armamos chido."

    p "Claro que sí, además tú dibujas bien padre, ¿qué estás haciendo ahí?"

    n "Emi se puso un poco nervioso y cerró ligeramente la libreta, pero luego sonrió y te la mostró."

    n "Era un boceto de Sun Wukong mezclado con un estilo medio anime."

    show emi nuca at emi_posicion

    emi "Nada, nomás practicando."

    emi "Oye, aprovechando... ¿Tú ya conoces bien el centro de Teziutlán?"

    emi "Como yo vengo de Teteles casi no me quedo por acá después de clases, pero hoy tengo que hacer un mandado por allá. Si quieres, al rato nos vamos juntos en la combi."

    p "Okey, yo también voy para el centro, así te enseño dónde están los mejores lugares para comprar material de dibujo."

    show emi sonrojo at emi_posicion

    emi "¡Yei! Trato hecho entonces >_<"

    n "El receso se pasó volando entre risas, pláticas sobre anime y planes para los proyectos de la semana."

    n "Al sonar el timbre, recogieron sus cosas y caminaron de regreso al edificio E."

    scene fondo_aula
    with fade

    n "Volvieron a su lugar de siempre. La segunda mitad de las clases transcurrió tranquila; entre apuntes y uno que otro chiste en voz baja para que no los cachara el profe, el tiempo se fue rápido."

    n "Las clases se terminaron otra vez."

    n "Tal como habían quedado, Emi guardó sus cosas, se puso su sudadera por el fresco de Aire Libre y salieron juntos hacia la parada de las combis."

    jump encuentro_tres_martes


# ============================================================
# ENCUENTRO DE LOS TRES - MARTES
# ============================================================

label encuentro_tres_martes:

    scene fondo_afuera
    with fade

    n "A la par, justo antes de abordar, se encontraron con Lalo, quien también iba de regreso rumbo al centro."

    show lalo saludando at lalo_izquierda
    with dissolve

    show emi saludo at emi_derecha
    with dissolve

    lalo "Qpd, niños! Ya van de salida?"

    emi "Holi Lalo! Sí, hoy toca ir a hacer un mandado al centro y [player_name] me va a hacer el paro de enseñarme por allá."

    lalo "Ah, pues qué coincidencia, yo también voy para allá. Vente, nos vamos los tres."

    n "El camino en la combi transcurrió con normalidad."

    n "Aunque ibas al lado de Emi, por ratos platicabas con ambos, o a veces Lalo y Emi se ponían a cotorrear entre ellos sobre las materias y los maestros del Tec."

    n "Viéndolos así se ven bastante amigables, cada quien tiene su «encanto»."

    n "Los dos son bastante lindos..."

    jump final_capitulo_1


# ============================================================
# FINAL DEL CAPITULO 1
# ============================================================

label final_capitulo_1:

    scene fondo_afuera
    with fade

    n "Fin del capítulo 1."

    return
