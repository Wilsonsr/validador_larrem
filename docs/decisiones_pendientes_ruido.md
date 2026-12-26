# Decisiones pendientes – temática ruido

Configuración 2026.12.1 (2026-12-26). Archivo generado con `herramientas/exportar_decisiones.py`; la fuente es `configuracion/ruido/decisiones_pendientes.yaml`.

Cada decisión describe una diferencia entre documentos que el validador no resuelve por su cuenta. Mientras no haya respuesta, se aplica el tratamiento de «Qué hace hoy el validador».

Fuentes: **GR** = guia_bases_ruido.docx; **IR** = 15. Inst_Ruido.docx; **DA** = DICCIONARIO_VARIABLES_ RUIDO_ADULTOS A I SEMESTRE 2026.xlsx; **DE** = DICCIONARIO_VARIABLES_RUIDO_ADOLESCENTE A I SEMESTRE 2026.xlsx; **DR** = Diagnóstico temática ruido – validador LARREM (26/12/2026).

## DP-R01. Formato (P-01)

*Poblaciones:* encuesta adultos, test de sueño adultos, encuesta adolescentes, test de somnolencia adolescentes

**Diferencia.** El diccionario describe códigos (Sexo 1 = Hombre, 2 = Mujer; Percibe ruido 1/2) y las bases traen textos (Mujer, A veces, Contributivo (EPS)).

**Fuentes.** DR Preguntas para el equipo, P-01

**Qué hace hoy el validador.** Mientras tanto: Se acepta el texto de la base y su código equivalente.

**Reglas enlazadas.** `RA_SEXO_DOMINIO`, `RA_AFILIACION_DOMINIO`, `RA_PERCIBE_DOMINIO`, `SA_SEXO_DOMINIO`, `SA_AFILIACION_DOMINIO`, `RE_SEXO_DOMINIO`, `RE_AFILIACION_DOMINIO`, `SE_SEXO_DOMINIO`, `SE_AFILIACION_DOMINIO`

**Pregunta.** ¿Se valida el texto que exporta SIVIGILA y se actualiza el diccionario?

**Respuesta.** _(pendiente)_

## DP-R02. Formato (P-02)

*Poblaciones:* encuesta adultos, test de sueño adultos, encuesta adolescentes, test de somnolencia adolescentes

**Diferencia.** El diccionario dice E = Suroccidente y C = Centro Oriente en el acta; en las bases es al revés (AR05E con Centro Oriente en 618 actas, AR05C con Sur Occidente en 507).

**Fuentes.** DR Preguntas para el equipo, P-02

**Qué hace hoy el validador.** Mientras tanto: Se valida como en las bases, igual que en aire.

**Reglas enlazadas.** `RA_ACTA_SUBRED`, `SA_ACTA_SUBRED`, `RE_ACTA_SUBRED`, `SE_ACTA_SUBRED`

**Pregunta.** ¿Se corrige el diccionario?

**Respuesta.** _(pendiente)_

## DP-R03. Formato (P-03)

*Poblaciones:* encuesta adultos, test de sueño adultos, encuesta adolescentes, test de somnolencia adolescentes

**Diferencia.** Tipo de documento: el diccionario de adultos no dice Documento de Extranjería ni Cédula de Extranjería como en la base, y el de adolescentes no incluye Cédula de Extranjería (1 caso).

**Fuentes.** DR Preguntas para el equipo, P-03

**Qué hace hoy el validador.** Mientras tanto: Lista de la base; el caso de adolescente como alerta.

**Reglas enlazadas.** `RA_TIPO_DOCUMENTO_DOMINIO`, `SA_TIPO_DOCUMENTO_DOMINIO`, `RE_TIPO_DOCUMENTO_DOMINIO`, `RE_TIPO_DOCUMENTO_CE`, `SE_TIPO_DOCUMENTO_DOMINIO`, `SE_TIPO_DOCUMENTO_CE`

**Pregunta.** ¿Cuál es la lista válida por población?

**Respuesta.** _(pendiente)_

## DP-R04. Formato (P-04)

*Poblaciones:* encuesta adultos, test de sueño adultos, encuesta adolescentes, test de somnolencia adolescentes

**Diferencia.** Otro_Barrio, Otra_EAPB, Factura_Visita, Nro_Adicion, Vigencia y P1_2_Otro_Barrio_Institución están en la base pero no en el diccionario.

**Fuentes.** DR Preguntas para el equipo, P-04

**Qué hace hoy el validador.** Mientras tanto: Solo Barrio/Otro_Barrio y EAPB/Otra_EAPB, según la guía.

**Reglas enlazadas.** `RA_BARRIO_REQUERIDO`, `RA_EAPB_OTRA`, `RA_VIGENCIA_2025`, `SA_BARRIO_REQUERIDO`, `SA_EAPB_OTRA`, `RE_BARRIO_REQUERIDO`, `RE_EAPB_OTRA`, `RE_VIGENCIA_2025`, `RE_COLEGIO_BARRIO_REQUERIDO`, `SE_BARRIO_REQUERIDO`, `SE_EAPB_OTRA`

**Pregunta.** ¿Qué valores admiten?

**Respuesta.** _(pendiente)_

## DP-R05. Formato (P-05)

*Poblaciones:* encuesta adultos, test de sueño adultos, encuesta adolescentes, test de somnolencia adolescentes

**Diferencia.** ¿Son la misma variable Teléfono/Telefono, Actividad_Laboral/P1_4_Actividad_Laboral, P4_2_1_Uso_SEAN_SSSN/P41_1_Uso_SEAN_SSSN, Afiliación_SGSS/Regimen y Otra_EAPB/Otra_EPS?

**Fuentes.** DR Preguntas para el equipo, P-05

**Qué hace hoy el validador.** Se aceptan como la misma variable mediante equivalencias de nombres de columna.

**Reglas enlazadas.** —

**Pregunta.** ¿Son la misma variable Teléfono/Telefono, Actividad_Laboral/P1_4_Actividad_Laboral, P4_2_1_Uso_SEAN_SSSN/P41_1_Uso_SEAN_SSSN, Afiliación_SGSS/Regimen y Otra_EAPB/Otra_EPS?

**Respuesta.** _(pendiente)_

## DP-R06. Test (P-06)

*Poblaciones:* test de sueño adultos

**Diferencia.** Las opciones del test difieren del diccionario (Sólo ligeramente problemático, Bastante mala, Muy mala, redacción de P10). La guía coincide con la base.

**Fuentes.** DR Preguntas para el equipo, P-06

**Qué hace hoy el validador.** Mientras tanto: Se usa la redacción de la guía.

**Reglas enlazadas.** `SA_PROBLEMA_DOMINIO`, `SA_CALIDAD_DOMINIO`, `SA_PAREJA_DOMINIO`

**Pregunta.** ¿Manda la guía?

**Respuesta.** _(pendiente)_

## DP-R07. Test (P-07)

*Poblaciones:* test de somnolencia adolescentes

**Diferencia.** Horas_Dormir en adolescentes: el diccionario dice 5-7, 7-8, 8-9 horas; la guía y la base, 5-6:59, 7-7:59, 8-8:59.

**Fuentes.** DR Preguntas para el equipo, P-07

**Qué hace hoy el validador.** Mientras tanto: Las categorías de la guía.

**Reglas enlazadas.** `SE_HORAS_DORMIR_DOMINIO`

**Pregunta.** ¿Cuál es la oficial?

**Respuesta.** _(pendiente)_

## DP-R08. Test (P-08)

*Poblaciones:* test de sueño adultos

**Diferencia.** El diccionario da al ICSP un rango de 0 a 20, pero 7 componentes de 0 a 3 suman hasta 21.

**Fuentes.** DR Preguntas para el equipo, P-08

**Qué hace hoy el validador.** Mientras tanto: 0 a 21.

**Reglas enlazadas.** `SA_ICSP_RANGO`

**Pregunta.** ¿El rango es 0 a 21?

**Respuesta.** _(pendiente)_

## DP-R09. Dominios (P-09)

*Poblaciones:* encuesta adultos

**Diferencia.** En afectación por lugar (P2_3) el diccionario admite NP y NA; la base trae N/A (876 en estudio, 338 en patio).

**Fuentes.** DR Preguntas para el equipo, P-09

**Qué hace hoy el validador.** Mientras tanto: N/A se acepta como NA.

**Reglas enlazadas.** `RA_AFECTACION_DOMINIO`

**Pregunta.** ¿Qué diferencia hay entre NP y NA, y N/A equivale a NA?

**Respuesta.** _(pendiente)_

## DP-R10. Dominios (P-10)

*Poblaciones:* encuesta adultos

**Diferencia.** Servicio militar: el diccionario admite 9 y NA; la guía dice que no debe haber 999 ni 9.

**Fuentes.** DR Preguntas para el equipo, P-10

**Qué hace hoy el validador.** Mientras tanto: Alerta si aparece 9.

**Reglas enlazadas.** `RA_SERVICIO_MILITAR_DOMINIO`, `RA_SERVICIO_MILITAR_9`

**Pregunta.** ¿Se admite 9?

**Respuesta.** _(pendiente)_

## DP-R11. Dominios (P-11)

*Poblaciones:* encuesta adultos, encuesta adolescentes

**Diferencia.** Tiempo de residencia: el instructivo pide mínimo 2 años, la guía 1 año y el diccionario dice que desde 2026 es 1 año. Hay 193 adultos con 1 año.

**Fuentes.** DR Preguntas para el equipo, P-11

**Qué hace hoy el validador.** Mientras tanto: Mínimo 1 año.

**Reglas enlazadas.** `RA_TIEMPO_RESIDENCIA_RANGO`, `RE_TIEMPO_RESIDENCIA_RANGO`

**Pregunta.** ¿El criterio 2026 es 1 año?

**Respuesta.** _(pendiente)_

## DP-R12. Saltos (P-12)

*Poblaciones:* encuesta adultos, encuesta adolescentes

**Diferencia.** Familiares con pérdida auditiva = No: el diccionario pide 999 en padres, abuelos y hermanos, y la base trae 2 (1.820 adultos y 1.260 adolescentes).

**Fuentes.** DR Preguntas para el equipo, P-12

**Qué hace hoy el validador.** Mientras tanto: Se aceptan 2 y 999.

**Reglas enlazadas.** `RA_FAMILIARES_NO`, `RA_FAMILIARES_DOMINIO`, `RE_FAMILIARES_NO`, `RE_FAMILIARES_DOMINIO`

**Pregunta.** ¿Cuál es correcto?

**Respuesta.** _(pendiente)_

## DP-R13. Saltos (P-13)

*Poblaciones:* encuesta adultos

**Diferencia.** 806 adultos que nunca perciben ruido tienen todas las molestias en No, incluido Ninguno.

**Fuentes.** DR Preguntas para el equipo, P-13

**Qué hace hoy el validador.** Mientras tanto: No se marca.

**Reglas enlazadas.** `RA_MOLESTIA_NINGUNO`

**Pregunta.** ¿Ninguno debería ser Sí, o todas 999?

**Respuesta.** _(pendiente)_

## DP-R14. Saltos (P-14)

*Poblaciones:* encuesta adultos, encuesta adolescentes

**Diferencia.** La guía dice que el valor de cada fuente de ruido va en 999 cuando las fuentes de P2_8 están en No, y las enumera todas.

**Fuentes.** DR Preguntas para el equipo, P-14

**Qué hace hoy el validador.** Mientras tanto: Cada valor depende de su fuente.

**Reglas enlazadas.** `RA_FUENTE_ACTIVIDADES_INDUSTRIALES_NO`, `RA_FUENTE_ACTIVIDADES_INDUSTRIALES_SI`, `RA_FUENTE_DISCOTECAS_BARES_NO`, `RA_FUENTE_DISCOTECAS_BARES_SI`, `RA_FUENTE_TRAFICO_AEREO_NO`, `RA_FUENTE_TRAFICO_AEREO_SI`, `RA_FUENTE_TRAFICO_TERRESTRE_NO`, `RA_FUENTE_TRAFICO_TERRESTRE_SI`, `RA_FUENTE_IGLESIAS_NO`, `RA_FUENTE_IGLESIAS_SI`, `RA_FUENTE_PREGONEO_NO`, `RA_FUENTE_PREGONEO_SI`, `RA_FUENTE_COMERCIO_NO`, `RA_FUENTE_COMERCIO_SI`, `RA_FUENTE_INSTITUCIONES_EDUCATIVAS_NO`, `RA_FUENTE_INSTITUCIONES_EDUCATIVAS_SI`, `RA_FUENTE_ENTORNO_HABITACIONAL_NO`, `RA_FUENTE_ENTORNO_HABITACIONAL_SI`, `RA_FUENTE_ESPACIO_PUBLICO_NO`, `RA_FUENTE_ESPACIO_PUBLICO_SI`, `RA_FUENTE_OTRO_NO`, `RA_FUENTE_OTRO_SI`, `RA_FUENTE_VALOR_DOMINIO`, `RA_FUENTE_OTRA_CUAL_NO`, `RA_FUENTE_OTRA_CUAL_SI`, `RE_FUENTE_ACTIVIDADES_INDUSTRIALES_NO`, `RE_FUENTE_ACTIVIDADES_INDUSTRIALES_SI`, `RE_FUENTE_DISCOTECAS_BARES_NO`, `RE_FUENTE_DISCOTECAS_BARES_SI`, `RE_FUENTE_TRAFICO_AEREO_NO`, `RE_FUENTE_TRAFICO_AEREO_SI`, `RE_FUENTE_TRAFICO_TERRESTRE_NO`, `RE_FUENTE_TRAFICO_TERRESTRE_SI`, `RE_FUENTE_IGLESIAS_NO`, `RE_FUENTE_IGLESIAS_SI`, `RE_FUENTE_PREGONEO_NO`, `RE_FUENTE_PREGONEO_SI`, `RE_FUENTE_COMERCIO_NO`, `RE_FUENTE_COMERCIO_SI`, `RE_FUENTE_INSTITUCIONES_EDUCATIVAS_NO`, `RE_FUENTE_INSTITUCIONES_EDUCATIVAS_SI`, `RE_FUENTE_ENTORNO_HABITACIONAL_NO`, `RE_FUENTE_ENTORNO_HABITACIONAL_SI`, `RE_FUENTE_ESPACIO_PUBLICO_NO`, `RE_FUENTE_ESPACIO_PUBLICO_SI`, `RE_FUENTE_OTRO_NO`, `RE_FUENTE_OTRO_SI`, `RE_FUENTE_VALOR_DOMINIO`, `RE_FUENTE_OTRA_CUAL_NO`, `RE_FUENTE_OTRA_CUAL_SI`

**Pregunta.** ¿Cada valor depende solo de su propia fuente?

**Respuesta.** _(pendiente)_

## DP-R15. Saltos (P-15)

*Poblaciones:* encuesta adultos, encuesta adolescentes

**Diferencia.** Lo mismo para las frecuencias de hábitos:

**Fuentes.** DR Preguntas para el equipo, P-15

**Qué hace hoy el validador.** Mientras tanto: Cada frecuencia depende de su hábito.

**Reglas enlazadas.** `RA_HABITO_AUDIFONOS_NO`, `RA_HABITO_AUDIFONOS_SI`, `RA_HABITO_MOTOCICLETA_NO`, `RA_HABITO_MOTOCICLETA_SI`, `RA_HABITO_DISCOTECA_NO`, `RA_HABITO_DISCOTECA_SI`, `RA_HABITO_TEJO_NO`, `RA_HABITO_TEJO_SI`, `RA_HABITO_POLIGONO_NO`, `RA_HABITO_POLIGONO_SI`, `RA_HABITO_FREC_DOMINIO`, `RE_HABITO_AUDIFONOS_NO`, `RE_HABITO_AUDIFONOS_SI`, `RE_HABITO_MOTOCICLETA_NO`, `RE_HABITO_MOTOCICLETA_SI`, `RE_HABITO_DISCOTECA_NO`, `RE_HABITO_DISCOTECA_SI`, `RE_HABITO_TEJO_NO`, `RE_HABITO_TEJO_SI`, `RE_HABITO_POLIGONO_NO`, `RE_HABITO_POLIGONO_SI`, `RE_HABITO_FREC_DOMINIO`

**Pregunta.** ¿cada frecuencia depende solo de su hábito?

**Respuesta.** _(pendiente)_

## DP-R16. Coherencia (P-16)

*Poblaciones:* encuesta adultos

**Diferencia.** La guía pide revisar insomnio frente a dificultad para dormir e interrupción del sueño, sin decir qué combinación es incoherente.

**Fuentes.** DR Preguntas para el equipo, P-16

**Qué hace hoy el validador.** Mientras tanto: Revisión humana.

**Reglas enlazadas.** `RA_INSOMNIO_REVISION`

**Pregunta.** ¿Por ejemplo, insomnio Sí con dificultad Nunca? ¿Error o alerta?

**Respuesta.** _(pendiente)_

## DP-R17. Coherencia (P-17)

*Poblaciones:* encuesta adultos, test de sueño adultos, encuesta adolescentes, test de somnolencia adolescentes

**Diferencia.** Población especial debe ser régimen subsidiado y migrante de otro país.

**Fuentes.** DR Preguntas para el equipo, P-17

**Qué hace hoy el validador.** Mientras tanto: Alerta.

**Reglas enlazadas.** `RA_PE_REGIMEN`, `RA_MIGRANTE_PAIS`, `SA_PE_REGIMEN`, `SA_MIGRANTE_PAIS`, `RE_PE_REGIMEN`, `RE_MIGRANTE_PAIS`, `SE_PE_REGIMEN`, `SE_MIGRANTE_PAIS`

**Pregunta.** ¿Es error o alerta, y aplica a desplazados y personas con discapacidad?

**Respuesta.** _(pendiente)_

## DP-R18. Coherencia (P-18)

*Poblaciones:* encuesta adultos, encuesta adolescentes

**Diferencia.** Horas de permanencia frente a ocupación: la guía pide concordancia pero no da un criterio.

**Fuentes.** DR Preguntas para el equipo, P-18

**Qué hace hoy el validador.** No hay regla: queda fuera de la validación automática hasta tener un criterio.

**Reglas enlazadas.** —

**Pregunta.** ¿Se deja como revisión humana?

**Respuesta.** _(pendiente)_

## DP-R19. Coherencia (P-19)

*Poblaciones:* encuesta adultos, encuesta adolescentes, test de sueño adultos

**Diferencia.** Canalización: en adolescentes, fumar, vapear o consumir sustancias exige canalizar; en adultos, no escuchar bien exige canalizar u observación.

**Fuentes.** DR Preguntas para el equipo, P-19

**Qué hace hoy el validador.** Mientras tanto: Solo las reglas escritas en la guía.

**Reglas enlazadas.** `RA_ESCUCHA_CANALIZAR`, `SA_EPWORTH_CANALIZACION`, `RE_ESCUCHA_CANALIZAR`, `RE_CANALIZAR_P4_FUMA`, `RE_CANALIZAR_P41_SSSN`, `RE_CANALIZAR_P4_PSICOACTIVAS`

**Pregunta.** ¿Aplica fumar también a adultos? ¿Dónde se registra la canalización por Epworth de 16 o más?

**Respuesta.** _(pendiente)_

## DP-R20. Coherencia (P-20)

*Poblaciones:* encuesta adultos, encuesta adolescentes

**Diferencia.** Personas en la unidad frente a tipo de unidad:

**Fuentes.** DR Preguntas para el equipo, P-20

**Qué hace hoy el validador.** No hay regla: no se marca ningún número de personas como atípico.

**Reglas enlazadas.** —

**Pregunta.** ¿desde cuántas personas se considera atípico (por ejemplo, en una habitación)?

**Respuesta.** _(pendiente)_

## DP-R21. Cruce (P-21)

*Poblaciones:* encuesta adultos, test de sueño adultos, encuesta adolescentes, test de somnolencia adolescentes

**Diferencia.** 21 test de adultos y 11 de adolescentes tienen fecha distinta a la de su encuesta.

**Fuentes.** DR Preguntas para el equipo, P-21

**Qué hace hoy el validador.** Mientras tanto: Alerta si la fecha difiere.

**Reglas enlazadas.** `XA_FECHA`, `XE_FECHA`

**Pregunta.** ¿Debe ser la misma fecha o hay un margen?

**Respuesta.** _(pendiente)_

## DP-R22. Cruce (P-22)

*Poblaciones:* encuesta adultos, test de sueño adultos, encuesta adolescentes, test de somnolencia adolescentes

**Diferencia.** ¿La llave del cruce es el documento (como en los archivos _CRUCE) o el acta? Si el acta no coincide, ¿cuál base se corrige?

**Fuentes.** DR Preguntas para el equipo, P-22

**Qué hace hoy el validador.** Mientras tanto: Llave documento; el acta distinta como error en el test.

**Reglas enlazadas.** `XA_TEST_FALTANTE`, `XA_ENCUESTA_FALTANTE`, `XA_ACTA`, `XE_TEST_FALTANTE`, `XE_ENCUESTA_FALTANTE`, `XE_ACTA`

**Pregunta.** ¿La llave del cruce es el documento (como en los archivos _CRUCE) o el acta? Si el acta no coincide, ¿cuál base se corrige?

**Respuesta.** _(pendiente)_

## DP-R23. Cruce (P-23)

*Poblaciones:* encuesta adultos, test de sueño adultos, encuesta adolescentes, test de somnolencia adolescentes

**Diferencia.** Horas de sueño frente a permanencia: adultos con horas numéricas y adolescentes con rangos (“mayor o estar entre el rango”).

**Fuentes.** DR Preguntas para el equipo, P-23

**Qué hace hoy el validador.** Adultos: alerta si las horas de sueño del test no son menores que las horas de permanencia de la encuesta. Adolescentes: no se ejecuta (las horas de sueño vienen en rangos).

**Reglas enlazadas.** `XA_HORAS_SUENO`

**Pregunta.** ¿Confirman la regla para cada población?

**Respuesta.** _(pendiente)_

## DP-R24. Puntajes (P-24)

*Poblaciones:* test de sueño adultos, test de somnolencia adolescentes

**Diferencia.** 149 test de adultos y 79 de adolescentes no tienen puntajes.

**Fuentes.** DR Preguntas para el equipo, P-24

**Qué hace hoy el validador.** El test sin puntaje se marca como alerta (etapa recodificación) y las sumas quedan no evaluables; no se marca como error.

**Reglas enlazadas.** `SA_TEST_CALIFICADO`, `SE_TEST_CALIFICADO`

**Pregunta.** ¿Se exigen en otra etapa o fecha, y quién califica?

**Respuesta.** _(pendiente)_

## DP-R25. Puntajes (P-25)

*Poblaciones:* test de somnolencia adolescentes

**Diferencia.** 35 test de Cleveland tienen algún componente distinto a la tabla del anexo 6 y 2 tienen todo en 0.

**Fuentes.** DR Preguntas para el equipo, P-25

**Qué hace hoy el validador.** Mientras tanto: Alerta, no error.

**Reglas enlazadas.** `SE_COMPONENTE_RESPUESTA`

**Pregunta.** ¿Confirman la tabla, con las preguntas 2, 5, 7, 11 y 13 invertidas?

**Respuesta.** _(pendiente)_

## DP-R26. Periodo (P-26)

*Poblaciones:* encuesta adultos, encuesta adolescentes

**Diferencia.** 23 encuestas fechadas en 2026 tienen la vigencia “Octubre - diciembre 2025”.

**Fuentes.** DR Preguntas para el equipo, P-26

**Qué hace hoy el validador.** Mientras tanto: Alerta.

**Reglas enlazadas.** `RA_VIGENCIA_2025`, `RE_VIGENCIA_2025`

**Pregunta.** ¿Es un error de vigencia?

**Respuesta.** _(pendiente)_
