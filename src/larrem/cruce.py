"""Cruce entre dos bases de la misma persona (por ejemplo, encuesta de ruido y test de sueño).

Las parejas se toman de las reglas de tipo `cruce` en modo `par_faltante` de la temática:
cada una define la base, la pareja y la llave. Aquí se calcula el resumen del emparejamiento
(cuántas encuestas tienen test, cuántas no, tests sin encuesta, acta y fecha distintas, por mes)
y se genera la base cruzada: la encuesta con columnas de control y las columnas propias del test.

El resumen no guarda valores personales: solo filas de Excel y conteos. La base cruzada sí
contiene todos los datos de las dos bases y se trata con la misma reserva que los originales.
"""
from __future__ import annotations

import io
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date
from typing import TYPE_CHECKING, Any

import xlsxwriter

from .normalizacion import interpretar_fecha
from .reglas import RegistroDatos

if TYPE_CHECKING:  # pragma: no cover
    from .configuracion import Tematica
    from .motor import ArchivoPreparado, ResultadoEjecucion

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
         "noviembre", "diciembre"]


@dataclass
class ResumenCruce:
    base: str
    par: str
    nombre_base: str
    nombre_par: str
    llave_base: str
    llave_par: str
    archivo_base: str
    archivo_par: str
    registros_base: int = 0
    registros_par: int = 0
    con_par: int = 0
    sin_par: int = 0
    par_sin_base: int = 0
    sin_llave_base: int = 0
    sin_llave_par: int = 0
    llaves_repetidas_par: int = 0
    acta_distinta: int = 0
    fecha_distinta: int = 0
    en_periodo: int | None = None
    en_periodo_con_par: int | None = None
    por_mes: list[tuple[str, int, int, int]] = field(default_factory=list)  # (aaaa-mm, registros, con par, sin par)
    # Filas de Excel (no valores) para construir la base cruzada
    parejas: dict[int, int] = field(default_factory=dict)          # fila base -> fila par
    filas_sin_par: list[int] = field(default_factory=list)
    filas_par_sin_base: list[int] = field(default_factory=list)
    acta_coincide: dict[int, bool] = field(default_factory=dict)    # fila base -> ¿acta igual?
    fecha_coincide: dict[int, bool] = field(default_factory=dict)

    @property
    def cobertura(self) -> float | None:
        return self.con_par / self.registros_base if self.registros_base else None

    def indicadores(self) -> list[tuple[str, Any]]:
        filas: list[tuple[str, Any]] = [
            (f"Registros en {self.nombre_base}", self.registros_base),
            (f"Registros en {self.nombre_par}", self.registros_par),
            ("Emparejados (con su pareja)", self.con_par),
            ("Sin pareja en la otra base", self.sin_par),
            (f"{self.nombre_par}: registros sin pareja", self.par_sin_base),
            ("Emparejados con acta distinta", self.acta_distinta),
            ("Emparejados con fecha de encuesta distinta", self.fecha_distinta),
            ("Sin llave (vacía) en la base", self.sin_llave_base),
            ("Sin llave (vacía) en la pareja", self.sin_llave_par),
            ("Llaves repetidas en la pareja (se usa la primera fila)", self.llaves_repetidas_par),
            ("Cobertura (emparejados / registros de la base)", self.cobertura),
        ]
        if self.en_periodo is not None:
            filas += [("Registros de la base en el periodo esperado", self.en_periodo),
                      ("…de ellos, emparejados", self.en_periodo_con_par)]
        return filas


def _llave(reg: RegistroDatos, var: str) -> str | None:
    c = reg.valores.get(var)
    if c is None or c.vacia:
        return None
    return re.sub(r"[\s.\-]", "", c.texto).upper() or None


def _fecha(reg: RegistroDatos, var: str) -> date | None:
    c = reg.valores.get(var)
    return interpretar_fecha(c)[0] if c is not None and not c.vacia else None


def definiciones_cruce(tem: "Tematica") -> list[tuple[str, str, str, str]]:
    """(base, par, llave_base, llave_par) de las reglas de cruce de la temática, sin repetir."""
    out, vistos = [], set()
    for r in tem.reglas:
        p = r.parametros
        if r.tipo != "cruce" or p.get("modo") != "par_faltante":
            continue
        d = (p["base"], p["par"], p.get("llave_base", p.get("llave")), p.get("llave_par", p.get("llave")))
        if d[:2] not in vistos:
            vistos.add(d[:2])
            out.append(d)
    return out


def calcular_cruces(tem: "Tematica", regs: list[RegistroDatos], periodo: tuple[date | None, date | None] = (None, None)
                    ) -> list[ResumenCruce]:
    out = []
    for base, par, lb, lp in definiciones_cruce(tem):
        rb = [g for g in regs if g.poblacion == base]
        rp = [g for g in regs if g.poblacion == par]
        if not rb or not rp:
            continue
        pb, pp = tem.poblacion(base), tem.poblacion(par)
        rc = ResumenCruce(base=base, par=par, nombre_base=pb.nombre, nombre_par=pp.nombre, llave_base=lb, llave_par=lp,
                          archivo_base=rb[0].archivo, archivo_par=rp[0].archivo,
                          registros_base=len(rb), registros_par=len(rp))
        idx: dict[str, RegistroDatos] = {}
        conteo = Counter()
        for g in rp:
            k = _llave(g, lp)
            if k is None:
                rc.sin_llave_par += 1
                continue
            conteo[k] += 1
            idx.setdefault(k, g)
        rc.llaves_repetidas_par = sum(1 for n in conteo.values() if n > 1)
        usadas: set[str] = set()
        meses: dict[str, list[int]] = defaultdict(lambda: [0, 0])
        ini, fin = periodo
        if ini or fin:
            rc.en_periodo = rc.en_periodo_con_par = 0
        for g in rb:
            k = _llave(g, lb)
            socio = idx.get(k) if k else None
            if k is None:
                rc.sin_llave_base += 1
            f = _fecha(g, pb.variable_fecha)
            mes = f"{f.year}-{f.month:02d}" if f else "sin fecha"
            meses[mes][0] += 1
            dentro = f is not None and (not ini or f >= ini) and (not fin or f <= fin)
            if rc.en_periodo is not None and dentro:
                rc.en_periodo += 1
            if socio is None:
                rc.sin_par += 1
                rc.filas_sin_par.append(g.fila_excel)
                continue
            usadas.add(k)
            rc.con_par += 1
            meses[mes][1] += 1
            if rc.en_periodo is not None and dentro:
                rc.en_periodo_con_par += 1
            rc.parejas[g.fila_excel] = socio.fila_excel
            ab, ap = g.valores.get(pb.variable_acta), socio.valores.get(pp.variable_acta)
            if ab is not None and ap is not None and not ab.vacia and not ap.vacia:
                igual = ab.texto.strip().upper() == ap.texto.strip().upper()
                rc.acta_coincide[g.fila_excel] = igual
                rc.acta_distinta += not igual
            fp = _fecha(socio, pp.variable_fecha)
            if f and fp:
                rc.fecha_coincide[g.fila_excel] = f == fp
                rc.fecha_distinta += f != fp
        for g in rp:
            k = _llave(g, lp)
            if k is not None and k not in usadas and idx.get(k) is g:
                rc.par_sin_base += 1
                rc.filas_par_sin_base.append(g.fila_excel)
        rc.por_mes = [(m, v[0], v[1], v[0] - v[1]) for m, v in sorted(meses.items())]
        out.append(rc)
    return out


def _nombre_mes(m: str) -> str:
    if re.fullmatch(r"\d{4}-\d{2}", m):
        return f"{MESES[int(m[5:]) - 1].capitalize()} {m[:4]}"
    return m


# ---------------------------------------------------------------- base cruzada
def nombre_base_cruzada(rc: ResumenCruce) -> str:
    return f"{rc.archivo_base.rsplit('.', 1)[0]}_CRUZADA.xlsx"


def generar_base_cruzada(res: "ResultadoEjecucion", rc: ResumenCruce, preparados: list["ArchivoPreparado"]) -> bytes:
    from .marcado import _escribir_valor  # misma escritura de valores que la base marcada

    hojas = {ap.nombre: ap.hoja for ap in preparados if ap.hoja is not None}
    hb, hp = hojas[rc.archivo_base], hojas[rc.archivo_par]
    ra = {a.archivo: a for a in res.archivos}
    est_b, est_p = ra[rc.archivo_base].estructura, ra[rc.archivo_par].estructura
    pb, pp = res.tem.poblacion(rc.base), res.tem.poblacion(rc.par)
    filas_b = dict(hb.filas)
    filas_p = dict(hp.filas)
    # Columnas del test que no están en la encuesta (por variable reconocida o, si no se reconoce, por encabezado)
    var_de_col_p = {c.indice: v for v, c in est_p.correspondencias.items()}
    vars_b = set(est_b.correspondencias)
    enc_b = {h.strip().lower() for h in hb.encabezados}
    cols_p = [i for i, h in enumerate(hp.encabezados)
              if (var_de_col_p.get(i) not in vars_b if i in var_de_col_p else h.strip().lower() not in enc_b)]
    idx_acta_p = est_p.correspondencias[pp.variable_acta].indice if pp.variable_acta in est_p.correspondencias else None
    idx_fecha_p = est_p.correspondencias[pp.variable_fecha].indice if pp.variable_fecha in est_p.correspondencias else None

    buf = io.BytesIO()
    wb = xlsxwriter.Workbook(buf, {"in_memory": True, "strings_to_numbers": False, "strings_to_formulas": False,
                                   "strings_to_urls": False})
    f = wb.add_format
    titulo = f({"bold": True, "font_size": 14, "font_color": "#1F3864"})
    negrita = f({"bold": True})
    nota = f({"italic": True, "font_color": "#595959"})
    enc = f({"bold": True, "bg_color": "#1F3864", "font_color": "white", "border": 1, "text_wrap": True, "valign": "top"})
    enc_ctrl = f({"bold": True, "bg_color": "#C65911", "font_color": "white", "border": 1, "text_wrap": True, "valign": "top"})
    enc_ts = f({"bold": True, "bg_color": "#375623", "font_color": "white", "border": 1, "text_wrap": True, "valign": "top"})
    pct = f({"num_format": "0.0%"})
    no_fmt = f({"bg_color": "#FFC7CE", "font_color": "#9C0006"})
    fecha_fmt = f({"num_format": "dd/mm/yyyy"})
    fecha_hora = f({"num_format": "dd/mm/yyyy hh:mm"})

    # Hoja 1: resumen
    ws = wb.add_worksheet("Resumen_cruce")
    ws.set_column(0, 0, 58)
    ws.set_column(1, 4, 16)
    ws.write(0, 0, f"Cruce: {pb.nombre} y {pp.nombre}", titulo)
    ws.write(1, 0, f"Llave: {rc.llave_base} (sin espacios, puntos ni guiones). Ejecución {res.id_ejecucion}, "
                   f"configuración {res.version_configuracion}.", nota)
    ws.write(2, 0, f"Base: {rc.archivo_base} · Pareja: {rc.archivo_par}", nota)
    fila = 4
    ws.write(fila, 0, "Indicador", enc)
    ws.write(fila, 1, "Cantidad", enc)
    for k, v in rc.indicadores():
        fila += 1
        ws.write(fila, 0, k)
        if isinstance(v, float):
            ws.write_number(fila, 1, v, pct)
        else:
            ws.write(fila, 1, "" if v is None else v)
    fila += 2
    ws.write(fila, 0, "Por mes de encuesta (base)", negrita)
    fila += 1
    for c, h in enumerate(["Mes", "Registros", "Emparejados", "Sin pareja", "Cobertura"]):
        ws.write(fila, c, h, enc)
    for m, n, con, sin in rc.por_mes:
        fila += 1
        ws.write(fila, 0, _nombre_mes(m))
        ws.write_number(fila, 1, n)
        ws.write_number(fila, 2, con)
        ws.write_number(fila, 3, sin)
        ws.write_number(fila, 4, con / n if n else 0, pct)
    fila += 2
    ws.write(fila, 0, "La hoja de la base tiene todas las columnas de la encuesta, las columnas de control (naranja) y las "
                      "columnas propias del test con el prefijo TS_ (verde).", nota)
    ws.write(fila + 1, 0, "Contiene datos personales de las dos bases: trátela con la misma reserva que los originales.", nota)

    # Hoja 2: base cruzada
    wsb = wb.add_worksheet(hb.hoja[:28] + "_X" if len(hb.hoja) > 28 else hb.hoja + "_X")
    control = ["Tiene_Pareja", "Fila_Pareja", "No_Acta_Pareja", "Acta_Coincide", "Fecha_Pareja", "Fecha_Coincide"]
    etiquetas = {"Tiene_Pareja": "Tiene_Test", "Fila_Pareja": "Fila_Test", "No_Acta_Pareja": "No_Acta_Test",
                 "Fecha_Pareja": "Fecha_Test"} if rc.par.startswith("test") else {}
    nb = len(hb.encabezados)
    for c, h in enumerate(hb.encabezados):
        wsb.write_string(0, c, h, enc)
    for j, h in enumerate(control):
        wsb.write_string(0, nb + j, etiquetas.get(h, h), enc_ctrl)
    for j, i in enumerate(cols_p):
        wsb.write_string(0, nb + len(control) + j, f"TS_{hp.encabezados[i]}", enc_ts)
    wsb.freeze_panes(1, 0)
    for r, (fe, vals) in enumerate(hb.filas, start=1):
        for c in range(nb):
            _escribir_valor(wsb, r, c, vals[c] if c < len(vals) else None, None, fecha_fmt, fecha_hora)
        fp = rc.parejas.get(fe)
        col = nb
        if fp is None:
            wsb.write_string(r, col, "No", no_fmt)
            continue
        vp = filas_p.get(fp, ())
        wsb.write_string(r, col, "Sí")
        wsb.write_number(r, col + 1, fp)
        _escribir_valor(wsb, r, col + 2, vp[idx_acta_p] if idx_acta_p is not None and idx_acta_p < len(vp) else None,
                        None, fecha_fmt, fecha_hora)
        if fe in rc.acta_coincide:
            wsb.write_string(r, col + 3, "Sí" if rc.acta_coincide[fe] else "No", None if rc.acta_coincide[fe] else no_fmt)
        _escribir_valor(wsb, r, col + 4, vp[idx_fecha_p] if idx_fecha_p is not None and idx_fecha_p < len(vp) else None,
                        None, fecha_fmt, fecha_hora)
        if fe in rc.fecha_coincide:
            wsb.write_string(r, col + 5, "Sí" if rc.fecha_coincide[fe] else "No", None if rc.fecha_coincide[fe] else no_fmt)
        for j, i in enumerate(cols_p):
            _escribir_valor(wsb, r, nb + len(control) + j, vp[i] if i < len(vp) else None, None, fecha_fmt, fecha_hora)
    wsb.autofilter(0, 0, max(len(hb.filas), 1), nb + len(control) + len(cols_p) - 1)

    # Hojas 3 y 4: registros sin pareja (sin datos personales: fila, ID, acta, fecha, subred)
    def lista(nombre_hoja: str, hoja, est, pob, filas_lista: list[int], texto: str) -> None:
        w = wb.add_worksheet(nombre_hoja)
        w.write(0, 0, texto, negrita)
        cols = [("Fila en el archivo", None), (pob.variable_id, pob.variable_id), (pob.variable_acta, pob.variable_acta),
                (pob.variable_fecha, pob.variable_fecha), (pob.variable_subred, pob.variable_subred)]
        for c, (h, _) in enumerate(cols):
            w.write(2, c, h, enc)
            w.set_column(c, c, 22)
        filas = dict(hoja.filas)
        for r, fe in enumerate(filas_lista, start=3):
            w.write_number(r, 0, fe)
            vals = filas.get(fe, ())
            for c, (_, v) in enumerate(cols[1:], start=1):
                if v in est.correspondencias:
                    i = est.correspondencias[v].indice
                    _escribir_valor(w, r, c, vals[i] if i < len(vals) else None, None, fecha_fmt, fecha_hora)
        if not filas_lista:
            w.write(3, 0, "Ninguno.", nota)

    lista("Sin_pareja", hb, est_b, pb, rc.filas_sin_par, f"{pb.nombre}: registros sin pareja en {pp.nombre}")
    lista("Pareja_sin_base", hp, est_p, pp, rc.filas_par_sin_base, f"{pp.nombre}: registros sin pareja en {pb.nombre}")
    wb.close()
    return buf.getvalue()


def generar_bases_cruzadas(res: "ResultadoEjecucion", preparados: list["ArchivoPreparado"]) -> dict[str, bytes]:
    return {nombre_base_cruzada(rc): generar_base_cruzada(res, rc, preparados) for rc in getattr(res, "cruces", [])}
