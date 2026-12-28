# Registro de cambios

Cada versión se identifica con `año.mes.número`. Es el valor de `version_configuracion` en el `tematica.yaml` de la temática que cambió: cada temática lleva su propia versión y la publicación toma la más reciente. El detalle de cada solicitud está en `docs/registro_solicitudes.csv`.

## 2026.12.2 – 26 de diciembre de 2026

Resumen del cruce y base cruzada (SOL-028). No cambia ninguna regla.

- Al cargar juntas la encuesta y el test, la aplicación muestra cuántas encuestas y tests hay, cuántas quedaron emparejadas (y la cobertura), cuántas encuestas no tienen test, cuántos tests no tienen encuesta y cuántas parejas tienen acta o fecha distinta, en total, en el periodo esperado y por mes.
- Nuevo botón **Base cruzada**: la encuesta completa con las columnas de control `Tiene_Test`, `Fila_Test`, `No_Acta_Test`, `Acta_Coincide`, `Fecha_Test` y `Fecha_Coincide`, seguidas de las columnas propias del test con el prefijo `TS_` (como los archivos _CRUCE que se hacían a mano). Trae también una hoja de resumen y las listas de encuestas sin test y tests sin encuesta (fila, ID, acta, fecha y subred). Los valores son fijos, no fórmulas.
- El reporte Excel tiene una hoja nueva, `J_Cruce`, con el resumen (sin datos personales).
- `validar_cli.py --marcar` guarda también la base cruzada e imprime el resumen del cruce.

## 2026.12.1 – 26 de diciembre de 2026

Nueva temática **ruido** (primera entrega, SOL-027). Las reglas de aire no cambian (aire sigue en 2026.11.2).

**Temática ruido**
- Cuatro poblaciones: encuesta de ruido de adultos (AR05), test de sueño de adultos (Pittsburgh y Epworth, AR05), encuesta de adolescentes (AR06) y test de somnolencia de adolescentes (Cleveland, AR06). La encuesta y el test comparten el prefijo del acta; el validador los distingue por sus columnas.
- Reglas de captura: identificación y acta (formato de 11 caracteres sin espacios, sigla de subred), fechas, edad y criterio de inclusión (18 a 64 y 11 a 17 años), dominios, saltos a 999, opciones «Ninguno», síndrome de afectación por ruido (3 o más síntomas), canalización, dirección y complemento por tipo de vivienda, colegio con la misma dirección, tiempos que no superan la edad, horas de sueño y horas en cama.
- Reglas de puntajes (etapa recodificación): suma de Epworth, suma de componentes e ICSP de Pittsburgh, componentes de Cleveland según la tabla del anexo 6 (provisional), puntajes de somnolencia, alerta y total. Epworth de 16 o más y Cleveland mayor de 40 quedan como revisión humana. Un test sin calificar es alerta y sus sumas quedan como no evaluables.
- Cruce encuesta–test por número de documento (`configuracion/ruido/reglas/50_cruces.yaml`): test faltante, encuesta faltante, acta distinta, fecha, sexo y fecha de nacimiento distintos y horas de sueño frente a permanencia.
- 26 decisiones pendientes (DP-R01 a DP-R26), las mismas preguntas del diagnóstico para el equipo: `docs/decisiones_pendientes_ruido.md`. Mientras no se respondan, se aplica el tratamiento provisional del diagnóstico.
- Cuatro bases de demostración sintéticas de ruido, con la encuesta y el test de cada persona emparejados y errores de cruce sembrados.
- No se infiere el sexo a partir del nombre, aunque la guía lo sugiere.

**Motor 1.2.0**
- Nuevo tipo de regla `cruce` (pareja entre dos bases cargadas). El hallazgo no muestra el número de documento.
- Nuevas funciones: `suma_puntajes`, `puntaje_por_respuesta`, `conteo_minimo`, `horas_en_cama`.
- `patron` con `sobre_original` (detecta espacios al inicio o al final) y `exclusion_ninguno` con `solo_contradiccion`.
- `cargar_configuracion(tematica=…)` y `tematicas_disponibles()`.

**Interfaz y herramientas**
- Selector de temática en la barra lateral; títulos, icono y ayuda según la temática. El historial muestra solo las ejecuciones de la temática elegida.
- `validar_cli.py --tematica ruido`; `exportar_decisiones.py ruido`; `generar_demo_sintetica.py --tematica ruido`.

## 2026.11.2 – 18 de noviembre de 2026

Primera versión publicada en GitHub. No cambia ninguna regla ni resultado.

**Interfaz**
- Nuevo diseño: encabezado, pasos numerados, tarjetas de resumen con los colores de la base marcada, pestaña «Panorama» con gráficos de hallazgos por población y por regla, y botones de descarga de las bases marcadas con el nombre de la población.

**Instalación y actualización**
- `requirements.txt` fija las versiones exactas de las librerías.
- `iniciar_validador.bat` detecta cuando cambia `requirements.txt` y reinstala solo (ya no hay que borrar `instalado.txt`).
- Nuevo `docs/actualizaciones.md`: cómo pedir, hacer, publicar y recibir actualizaciones, cómo actualizar librerías, cómo agregar temáticas y continuidad.
- Motor 1.1.0 (recoge los cambios de 2026.11.1: requerido con alternativa, colegios por mayoría, variables opcionales).

**Empaquetado (26/11/2026)**
- `iniciar_validador.bat` simplificado (sin cambio de página de códigos ni actualización de pip) para reducir alertas falsas de antivirus. Sin cambios en reglas ni resultados.

**Repositorio público**
- Bases de demostración nuevas, **sintéticas** (150, 100 y 150 registros): ningún registro corresponde a una persona y tienen errores sembrados de todas las severidades. Reemplazan a las anonimizadas, que derivaban de bases reales y ya no se distribuyen. Generador: `herramientas/generar_demo_sintetica.py`.
- Se retiraron nombres de personas de la documentación.

## 2026.11.1 – 14 de noviembre de 2026

Revisión del equipo técnico (`docs/solicitudes/2026-11-14_revision_validador.txt`): 26 solicitudes, 17 aplicadas.

**Base marcada**
- La revisión humana se colorea en azul con su comentario (SOL-004). No suma en la columna de hallazgos.

**Reglas corregidas**
- Barrio puede ir vacío si Otro_Barrio tiene dato (SOL-001).
- P22_Localidad tiene regla y mensaje propios: es la localidad del embarazo, no la del colegio (SOL-002).
- La regla `E_P38_SI` pasa a llamarse `E_P40_REQUERIDA` y explica que la celda por corregir es P40 (SOL-006).
- Colegios: se marca solo el valor minoritario de dirección, localidad, UPZ y barrio; con empate se marcan todos (SOL-009).

**Reglas más estrictas o nuevas**
- El 99 pasa de revisión humana a alerta en las tres poblaciones (SOL-010, SOL-020, SOL-024).
- Ausentismo = 99 cuando el niño asiste al colegio es error (SOL-011).
- Tipo de vivienda frente al complemento de la dirección, como alerta provisional (SOL-007).
- Inquilinato: hasta 2 encuestas en la misma dirección (SOL-008).
- Tarjeta de identidad desde los 8 años, como alerta provisional (SOL-005).
- Errores de digitación en el correo (SOL-012).
- P42 = 1 en 5 a 14: revisar la recomendación en observaciones (SOL-019).

**Reglas retiradas**
- `M5_P21_P25_CONFIRMAR` (bajo peso frente a edad gestacional) deja de ejecutarse, a condición de que se ajuste el instructivo (SOL-003).

**No aplicadas o en espera:** SOL-013 a SOL-017, SOL-022, SOL-023, SOL-025 y SOL-026 (ver el registro).

**Motor:** variables opcionales en el catálogo; parámetros `alternativa` (requerido), `marcar: minoria` (consistencia_grupo) y `esperado` (condicional).

## 2026.10.4 – 20 de octubre de 2026
- Tabaquismo pesado: se calcula para quien fuma o fumó (P18 o P19 = 1); frecuencia semanal ÷ 7; meses ÷ 12.
- Decisiones DP-02, DP-03 y DP-06 aplicadas según el diccionario.
- Nueva base marcada (`_MARCADA.xlsx`) con errores y alertas coloreados.

## 2026.10.1 – 10 de octubre de 2026
- Primera versión: 452 reglas para las tres poblaciones de aire, reporte Excel, historial y comparación entre cortes.
