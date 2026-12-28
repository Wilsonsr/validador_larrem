"""Pruebas de la temática RUIDO y de los tipos y funciones agregados para ella. Datos sintéticos."""
from collections import Counter

import pytest
from conftest import libro_sintetico, regla, registro

from larrem.motor import Parametros, cargar_configuracion, preparar_archivo, tematicas_disponibles, validar
from larrem.reglas import CUMPLE, IMPLEMENTACIONES, INCUMPLE, NO_APLICA, NO_EVALUABLE, Contexto, variables_requeridas

POBS = ["enc_adultos", "test_adultos", "enc_adolescentes", "test_adolescentes"]


@pytest.fixture(scope="module")
def ruido():
    return cargar_configuracion(tematica="ruido")


def correr(r, regs, pob="enc_adultos"):
    return list(IMPLEMENTACIONES[r.tipo](r, regs, Contexto(poblacion=pob)))


def estados(res):
    return Counter(x.estado for x in res)


# ---------------------------------------------------------------- configuración
def test_tematicas_disponibles():
    cods = [c for c, _, _ in tematicas_disponibles()]
    assert cods[0] == "aire" and "ruido" in cods


def test_configuracion_ruido_carga(ruido):
    assert [p.codigo for p in ruido.poblaciones] == POBS
    assert len(ruido.decisiones) == 26
    assert {d.id for d in ruido.decisiones} == {f"DP-R{i:02d}" for i in range(1, 27)}
    ids = {r.id for r in ruido.reglas}
    assert len(ids) == len(ruido.reglas)
    for d in ruido.decisiones:
        assert set(d.reglas) <= ids


def test_reglas_ruido_usan_variables_del_catalogo(ruido):
    cat = {p.codigo: {v.nombre for v in p.variables} for p in ruido.poblaciones}
    for r in ruido.reglas:
        if r.tipo == "cruce":
            assert {r.parametros["base"], r.parametros["par"]} <= set(cat)
            continue
        for p in r.poblaciones:
            assert variables_requeridas(r) <= cat[p], (r.id, p, variables_requeridas(r) - cat[p])


def test_ids_de_regla_sin_tildes(ruido):
    assert all(r.id.isascii() for r in ruido.reglas)


def test_no_se_infiere_sexo_por_nombre(ruido):
    # La guía sugiere revisar el sexo contra el nombre; el validador no lo hace.
    for r in ruido.reglas:
        if r.tipo != "requerido" and "Sexo" in variables_requeridas(r):
            assert not any(v.startswith("Nombre") for v in variables_requeridas(r)), r.id


# ---------------------------------------------------------------- detección
def _cabecera(ruido, pob):
    return [v.nombre for v in next(p for p in ruido.poblaciones if p.codigo == pob).variables]


@pytest.mark.parametrize("pob,acta", [("enc_adultos", "AR05E000001"), ("test_adultos", "AR05E000001"),
                                      ("enc_adolescentes", "AR06S000001"), ("test_adolescentes", "AR06S000001")])
def test_deteccion_poblacion(ruido, pob, acta):
    cab = _cabecera(ruido, pob)
    fila = [None] * len(cab)
    fila[cab.index("No_Acta")] = acta
    ap = preparar_archivo(ruido, libro_sintetico(cab, [fila]), "base.xlsx")
    assert ap.poblacion == pob


# ---------------------------------------------------------------- tipos y funciones nuevas
def test_patron_sobre_original_detecta_espacios():
    r = regla(tipo="patron", variables=["No_Acta"], parametros={"patron": r"AR05[NSEC]\d{6}", "sobre_original": True})
    res = correr(r, [registro({"No_Acta": "AR05E000001"}), registro({"No_Acta": " AR05E000002"}, 3),
                     registro({"No_Acta": "AR05E000003 "}, 4)])
    assert [x.estado for x in res] == [CUMPLE, INCUMPLE, INCUMPLE]


def test_exclusion_ninguno_solo_contradiccion():
    r = regla(tipo="exclusion_ninguno", variables=["N"], parametros={"opciones": ["A", "B"], "ninguno": "N", "solo_contradiccion": True})
    res = correr(r, [registro({"A": 2, "B": 2, "N": 2}), registro({"A": 1, "B": 2, "N": 1}, 3), registro({"A": 1, "B": 2, "N": 2}, 4)])
    assert [x.estado for x in res] == [CUMPLE, INCUMPLE, CUMPLE]


def test_suma_puntajes_con_mapa_y_sin_calificar():
    r = regla(tipo="funcion", variables=["T"], parametros={"nombre": "suma_puntajes", "args": {"destino": "T", "items": ["A", "B"]},
                                                           "opciones": {"mapa": {"Nunca": 0, "Alta": 3}}})
    res = correr(r, [registro({"A": "Nunca se queda dormido", "B": "Alta probabilidad", "T": 3}),
                     registro({"A": "Alta", "B": "Alta", "T": 5}, 3), registro({"A": "Alta", "B": "Alta", "T": None}, 4)])
    assert [x.estado for x in res] == [CUMPLE, INCUMPLE, NO_EVALUABLE]


def test_puntaje_por_respuesta_invertido():
    r = regla(tipo="funcion", variables=["C1", "C2"],
              parametros={"nombre": "puntaje_por_respuesta", "args": {"pares": [["I1", "C1"], ["I2", "C2"]]},
                          "opciones": {"mapa": {"Nunca": 1, "Rara vez": 2, "Algunas veces": 3, "A menudo": 4, "Casi todos": 5},
                                       "invertidos": [2]}})
    ok = registro({"I1": "A menudo", "C1": 4, "I2": "A menudo", "C2": 2})
    mal = registro({"I1": "A menudo", "C1": 4, "I2": "A menudo", "C2": 4}, 3)
    assert set(estados(correr(r, [ok]))) == {CUMPLE}
    assert INCUMPLE in estados(correr(r, [mal]))


def test_conteo_minimo_sindrome():
    r = regla(tipo="funcion", variables=["S"], parametros={"nombre": "conteo_minimo", "args": {"destino": "S", "opciones": ["A", "B", "C", "D"]},
                                                           "opciones": {"umbral": 3}})
    res = correr(r, [registro({"A": 1, "B": 1, "C": 1, "D": 2, "S": 1}), registro({"A": 1, "B": 1, "C": 2, "D": 2, "S": 1}, 3),
                     registro({"A": 1, "B": 1, "C": 1, "D": 2, "S": 2}, 4), registro({"A": 1, "B": 2, "C": 2, "D": 2, "S": 2}, 5)])
    assert [x.estado for x in res] == [CUMPLE, INCUMPLE, INCUMPLE, CUMPLE]


def test_horas_en_cama_cruza_medianoche():
    r = regla(tipo="funcion", variables=["H"], parametros={"nombre": "horas_en_cama", "args": {"acostar": "A", "despertar": "D", "horas": "H"}})
    res = correr(r, [registro({"A": "22:00", "D": "06:00", "H": 7}), registro({"A": "23:30", "D": "05:00", "H": 8}, 3)])
    assert [x.estado for x in res] == [CUMPLE, INCUMPLE]


# ---------------------------------------------------------------- cruce encuesta–test
def _cruce(modo, **extra):
    return regla(tipo="cruce", variables=["Identificación"], poblaciones=["enc_adultos", "test_adultos"],
                 parametros={"alcance": "lote", "base": "enc_adultos", "par": "test_adultos", "llave": "Identificación", "modo": modo, **extra})


def _pareja():
    enc = [registro({"Identificación": "100", "No_Acta": "AR05E000001", "F": "2026-03-01"}, 2, "enc_adultos", "e.xlsx"),
           registro({"Identificación": "200", "No_Acta": "AR05E000002", "F": "2026-03-02"}, 3, "enc_adultos", "e.xlsx")]
    tst = [registro({"Identificación": "1.00", "No_Acta": "AR05E000001", "F": "01/03/2026"}, 2, "test_adultos", "t.xlsx"),
           registro({"Identificación": "300", "No_Acta": "AR05E000009", "F": "2026-03-05"}, 3, "test_adultos", "t.xlsx")]
    return enc + tst


def test_cruce_faltantes():
    regs = _pareja()
    falta_test = correr(_cruce("par_faltante"), regs)
    assert [(x.registro.id_registro if hasattr(x, "registro") else None, x.estado) for x in falta_test][1][1] == INCUMPLE
    assert estados(falta_test) == {CUMPLE: 1, INCUMPLE: 1}
    falta_enc = correr(_cruce("base_faltante"), regs)
    assert estados(falta_enc) == {CUMPLE: 1, INCUMPLE: 1}
    # el hallazgo no expone el número de documento
    assert all("100" not in (x.observado or "") and "300" not in (x.observado or "") for x in falta_test + falta_enc)


def test_cruce_igual_y_fecha():
    regs = _pareja()
    acta = correr(_cruce("igual", var_base="No_Acta", var_par="No_Acta"), regs)
    assert estados(acta) == {CUMPLE: 1, NO_APLICA: 1}
    fecha = correr(_cruce("igual", var_base="F", var_par="F", fecha=True), regs)
    assert estados(fecha) == {CUMPLE: 1, NO_APLICA: 1}


def test_cruce_sin_la_otra_base_no_produce_resultados():
    regs = [g for g in _pareja() if g.poblacion == "enc_adultos"]
    assert correr(_cruce("par_faltante"), regs) == []


def test_validacion_lote_ruido_con_cruce(ruido):
    cab_e, cab_t = _cabecera(ruido, "enc_adultos"), _cabecera(ruido, "test_adultos")

    def fila(cab, **v):
        f = [None] * len(cab)
        for k, x in v.items():
            f[cab.index(k)] = x
        return f
    e = preparar_archivo(ruido, libro_sintetico(cab_e, [fila(cab_e, No_Acta="AR05E000001", Identificación="11", ID_SIVIGILA=1)]), "e.xlsx")
    t = preparar_archivo(ruido, libro_sintetico(cab_t, [fila(cab_t, No_Acta="AR05E000002", Identificación="11", ID_SIVIGILA=2)]), "t.xlsx")
    res = validar(ruido, [e, t], Parametros(etapa="captura"))
    reglas = {h.regla for h in res.hallazgos}
    assert "XA_ACTA" in reglas
    assert "XA_TEST_FALTANTE" not in reglas and "XA_ENCUESTA_FALTANTE" not in reglas


# ---------------------------------------------------------------- resumen y base cruzada
def test_resumen_y_base_cruzada(ruido):
    import io

    import openpyxl

    from larrem.cruce import generar_bases_cruzadas
    from larrem.reportes import generar_reporte
    cab_e, cab_t = _cabecera(ruido, "enc_adultos"), _cabecera(ruido, "test_adultos")

    def fila(cab, **v):
        f = [None] * len(cab)
        for k, x in v.items():
            f[cab.index(k)] = x
        return f
    enc = [fila(cab_e, ID_SIVIGILA=1, No_Acta="AR05E000001", Identificación="11", Fecha_Encuesta="2026-03-01"),
           fila(cab_e, ID_SIVIGILA=2, No_Acta="AR05E000002", Identificación="22", Fecha_Encuesta="2026-03-02"),
           fila(cab_e, ID_SIVIGILA=3, No_Acta="AR05E000003", Identificación="33", Fecha_Encuesta="2026-04-02")]
    tst = [fila(cab_t, ID_SIVIGILA=9, No_Acta="AR05E000001", Identificación="1.1", Fecha_Encuesta="2026-03-01", EPWORTH=4),
           fila(cab_t, ID_SIVIGILA=8, No_Acta="AR05E000009", Identificación="22", Fecha_Encuesta="2026-03-05", EPWORTH=7),
           fila(cab_t, ID_SIVIGILA=7, No_Acta="AR05E000007", Identificación="44", Fecha_Encuesta="2026-03-05")]
    aps = [preparar_archivo(ruido, libro_sintetico(cab_e, enc), "e.xlsx"), preparar_archivo(ruido, libro_sintetico(cab_t, tst), "t.xlsx")]
    res = validar(ruido, aps, Parametros(etapa="captura"))
    assert len(res.cruces) == 1
    rc = res.cruces[0]
    assert (rc.registros_base, rc.registros_par, rc.con_par, rc.sin_par, rc.par_sin_base) == (3, 3, 2, 1, 1)
    assert (rc.acta_distinta, rc.fecha_distinta) == (1, 1)
    assert [m[0] for m in rc.por_mes] == ["2026-03", "2026-04"]
    out = generar_bases_cruzadas(res, aps)
    wb = openpyxl.load_workbook(io.BytesIO(out["e_CRUZADA.xlsx"]))
    ws = wb.worksheets[1]
    h = [c.value for c in ws[1]]
    assert "Tiene_Test" in h and "Acta_Coincide" in h and "TS_EPWORTH" in h
    assert "TS_Identificación" not in h  # columnas comunes no se repiten
    col = {n: i for i, n in enumerate(h)}
    filas = list(ws.iter_rows(min_row=2, values_only=True))
    assert [f[col["Tiene_Test"]] for f in filas] == ["Sí", "Sí", "No"]
    assert [f[col["TS_EPWORTH"]] for f in filas] == [4, 7, None]
    assert filas[1][col["Acta_Coincide"]] == "No"
    rep = openpyxl.load_workbook(io.BytesIO(generar_reporte(res)))
    assert "J_Cruce" in rep.sheetnames
