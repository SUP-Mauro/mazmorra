# Tiene que haber un desafio aritmetico
# Tiene que haber varios objetos que se tienen que coger, y más adelante mirar si el usuario lo tiene o no lo tiene
from random import randint
numero_aleatorio = randint(1, 10)
respuesta = numero_aleatorio * 10
titulo = "El escape de Atahualpa"
print(f"{"-" * len(titulo)}")
print(titulo)
print(f"{"-" * len(titulo)}")

print("""
Eres el Inca Atahualpa fuiste raptado en un laberinto español, \n
Tu hermano Huascar fue asesinado, mientras que tu pudiste esconderte \n
Tu mision es escapar vivo de este laberinto y contarle a todo tu ejercito\n
Sobre la traición de los españoles. Tienes que superar muchos obstaculos \n
y salvar a todo tu imperio de la invasión española.\n
""")

print("""Recibiste la sagrada bendición de los apus y los guardias dejaron abierta \n
la puerta y tienes que tomar una decisión\n""")

decision = input("""A - Sales por la derecha hacia una puerta de madera\n
B - Sales por la izquierda y asfixias al guardia que esta descansando al lado de tu celda para\n
entrar en una habitación que dice armeria
                 \n""")

if decision == 'A':
    print("Saliste por la derecha hacia la puerta de madera\n")
    siguientePasoA = input("""Llegaste a la puerta de madera ves dos puertas y tienes que tomar una decisión\n
Opcion A - Vas hacia una puerta de metal que dice algo en un idioma que desconoces 'Salida'\n
Opcion B - Vas hacia el salon con la puerta dorada abierta y con mucho oro dentro de ella
                           \n""") 
    if siguientePasoA == 'A':
        print("Eres un hombre decidido, no te dejaste llevar por la avaricia, pudiste escapar y salvaste al imperio inca")
    elif siguientePasoA == 'B':
        print("Eres más avaro que el traidor de Francisco Pizarro, los apus te castigaran con la muerte y condenaste a tu imperio")
    else:
        print("No pudiste tomar una decisión llegaron los guardias y te ejecutaron, eres un OPA")

elif decision == 'B':
    hacha = False
    print("Saliste por la izquierda y asfixiaste al guardia, rumbo hacia la armeria")
    siguientePasoB = input("""Llegaste hacia la armeria y ves un hacha adentro. ¿Lo tomas o no lo tomas (SI / NO)?\n""")
    if siguientePasoB == 'SI':
        hacha = True
        print('Cogiste el hacha porque puede ser de ayuda más adelante')
    else:
        print('No cogiste el hacha porque se te hacia muy pesado')

    print("¿Saliste de la armeria, sigues tu camino por un callejon y en eso te encuentras cerca a un Español a caballo que haces?")

    paso2 = input(""""Opcion A - Saltas a su espalda y lo atacas a matar\n
Opcion B - Te tiras al suelo haciendote el muerto\n""")
    if paso2 == 'A' and hacha == True:
        print('Genial saltaste a su espalda y lo decapitaste con el hacha')
        montar = False
        caballo = input('''El caballo se quedo sin jinete, ¿Lo montas o lo dejaras ahi?\n
Opcion A - Lo monto\n
Opcion B - No lo monto, lo dejo libre\n''')
        if caballo == 'A':
            montar = True
            print('Excelente decision, tomaste el caballo')
        else:
            print('Decidiste ir a pie')

        print('Llegaste a hacia un tunel y ves una luz al fondo que sera')
        tunel = input('''Opcion A - Tienes la confianza de que los Apus estan de tu lado y sigues por ese camino\n
Opcion B - Decides dar marcha atras para buscar otro camino\n''')
        if tunel == 'A':
            escape = False
            print('Haz sido bendecido, por los apus, llegaste a una habitacion donde se halla manco Inca')
            print('El te ve cambiado ya que por las torturas desfiguraron tu rostro, para confirmar que eres tú, decide hacerte una pregunta aritmetica')
            preAritmetica = int(input(f"Cual es la multiplicación de {numero_aleatorio} * 10\n"))
            if preAritmetica == respuesta:
                escape = True
                print('''Respondiste correctamente, solo Atahualpa el genio entre los genios podria responderlo\n
Manco inca te da la llave para poder salir del laberinto\n''')
                if escape == True and montar == True:
                    print('''Manco Inca te ayudo a escapar y menos mal que llevas el caballo, con eso los españoles no te podran alcanzar'\n
Avisaste a tu imperio y pudieron exterminar a todos los españoles antes de que lleguen más refuerzos''')
                elif escape == True and montar == False:
                    print('''Manco Inca te ayudo a escapar, lamentablemente los españoles te alcanzaron porque los caballos de ellos corrieron más rapido que tu\n
Debiste haber tomado el caballo, fuiste ejecutado y tambien Manco Inca. Los españoles conquistaron el Tahuantinsuyo\n''')
                else:
                    print('''Demoraste mucho en decidir irte, los españoles te atraparon, Te ejecutaran''')

            elif preAritmetica != respuesta:
                print('Fallaste, Manco Inca duda de ti, y manda a llamar a los españoles, para que te ejecuten')


               

        elif tunel == 'B':
            print('Decidiste dar marcha atras, lastimosamente los guardias ya fueron avisados sobre tu escape e iban tras tus pasos, Moriste')
        

    
    elif paso2 == 'A' and hacha == False:
        print('Genial saltaste a su espalda pero no llevas un arma, el chaval agarro un cuchillo y te apuñalo, moriste')

    elif paso2 == 'B':
        print('Resultaste ser un cobarde y el español te vio a lo lejos tirado y opto por dispararte, moriste')


else:
    print("Decisión incorrecta, el guardia se desperto, vio tu puerta abierta y te metio una onda vital")