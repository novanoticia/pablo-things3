#!/usr/bin/env python3
"""Validate and query the observed Things snapshot; standard library, read-only."""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

TZ = ZoneInfo('Europe/Madrid')
MONTHS = {m: i for i, m in enumerate('ene feb mar abr may jun jul ago sept oct nov dic'.split(), 1)}
MONTHS['sep'] = 9
FIELDS = set('id titulo tipo estado contenedor id_contenedor encabezamiento es_entrada en_registro notas lista_verificacion etiquetas etiquetas_coincidentes fecha_inicio plazo fecha_recordatorio fecha_creacion fecha_modificacion fecha_finalizacion inicio de_noche'.split())
DATES = ('fecha_inicio', 'plazo', 'fecha_recordatorio', 'fecha_creacion', 'fecha_modificacion', 'fecha_finalizacion')
GROUPS = ('atrasadas', 'hoy', 'futuras', 'sin_fecha')


def unique_keys(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError('Clave JSON duplicada: ' + key)
        out[key] = value
    return out


def iso(value):
    if not isinstance(value, str):
        raise ValueError('Fecha ISO no textual')
    d = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if d.utcoffset() is None:
        raise ValueError('Fecha ISO sin zona horaria')
    return d.astimezone(TZ)


def local_date(value):
    if value == '':
        return None
    m = re.fullmatch(r'(\d{1,2})\s+([a-z]+)\.?\s+(\d{4}),\s*(\d{1,2}):(\d{2})', value.strip().lower())
    if not m or m[2] not in MONTHS:
        raise ValueError('Formato de fecha no reconocido')
    return datetime(int(m[3]), MONTHS[m[2]], int(m[1]), int(m[4]), int(m[5]), tzinfo=TZ)


def load_snapshot(path, now):
    obj = json.loads(Path(path).read_text(encoding='utf-8-sig'), object_pairs_hook=unique_keys)
    if not isinstance(obj, dict) or not {'fecha_exportacion', 'total', 'tareas'} <= obj.keys():
        raise ValueError('Esquema de raíz no reconocido')
    stamp = iso(obj['fecha_exportacion'])
    age = (now.timestamp() - stamp.timestamp()) / 3600
    if age < 0:
        raise ValueError('Exportación posterior a la hora de consulta')
    raw = obj['tareas']
    if not isinstance(raw, list) or type(obj['total']) is not int or obj['total'] != len(raw):
        raise ValueError('Total y longitud del array no coinciden')
    by_id, records = {}, []
    for idx, row in enumerate(raw, 1):
        if not isinstance(row, dict) or not FIELDS <= row.keys() or any(not isinstance(row[k], str) for k in FIELDS):
            raise ValueError(f'Campos o tipos no reconocidos en registro {idx}')
        ident = row['id']
        if not re.fullmatch(r'[A-Za-z0-9_-]+', ident):
            raise ValueError(f'ID ausente o inválido en registro {idx}')
        if ident in by_id:
            if by_id[ident] != row:
                raise ValueError(f'ID duplicado con conflicto en registro {idx}')
            continue
        by_id[ident] = row
        if row['tipo'] != 'Tarea' or row['estado'] != 'Abierta':
            raise ValueError(f'Tipo o estado no reconocido en registro {idx}')
        if any(row[k] not in ('Sí', 'No') for k in ('es_entrada', 'en_registro', 'de_noche')):
            raise ValueError(f'Indicador no reconocido en registro {idx}')
        try:
            dates = {key: local_date(row[key]) for key in DATES}
        except ValueError as exc:
            raise ValueError(f'Fecha no reconocida en registro {idx}') from exc
        start, deadline = (dates[k].date() if dates[k] else None for k in ('fecha_inicio', 'plazo'))
        today = now.date()
        days = [d for d in (start, deadline) if d is not None]
        late_start = start is not None and start < today
        late_due = deadline is not None and deadline < today
        group = ('atrasadas' if late_start or late_due else 'hoy' if today in days else 'futuras' if days else 'sin_fecha')
        records.append(dict(row, consulta={
            'enlace': 'things:///show?id=' + quote(ident, safe=''),
            'grupo': group, 'inicio_atrasado': late_start, 'plazo_vencido': late_due,
            'inicio_hoy': start == today, 'plazo_hoy': deadline == today,
            'inicio_futuro': start is not None and start > today,
            'plazo_futuro': deadline is not None and deadline > today,
            'recordatorio_hoy': dates['fecha_recordatorio'] is not None and dates['fecha_recordatorio'].date() == today,
            'fecha_inicio_dia': start.isoformat() if start else None,
            'plazo_dia': deadline.isoformat() if deadline else None,
            'fechas_normalizadas': {k: v.isoformat() if v else None for k, v in dates.items()},
            'fecha_orden': min(days).isoformat() if days else None,
        }))
    records.sort(key=lambda t: (GROUPS.index(t['consulta']['grupo']), t['consulta']['fecha_orden'] or '9999', t['titulo'].casefold(), t['id']))
    metadata = {'archivo': Path(path).name, 'fecha_exportacion': stamp.isoformat(), 'fecha_consulta': now.isoformat(), 'antiguedad_horas': round(age, 2), 'aviso_mas_24h': age > 24, 'total_declarado': obj['total'], 'total_ids_unicos': len(records), 'duplicados_identicos': len(raw) - len(records), 'cobertura': 'instantánea de tareas abiertas; no sincronización en vivo'}
    return metadata, records


def counts(rows):
    return dict({g: sum(r['consulta']['grupo'] == g for r in rows) for g in GROUPS}, total=len(rows), con_inicio=sum(bool(r['fecha_inicio']) for r in rows), con_plazo=sum(bool(r['plazo']) for r in rows), programadas=sum(bool(r['fecha_inicio'] or r['plazo']) for r in rows), plazos_vencidos=sum(r['consulta']['plazo_vencido'] for r in rows), inicios_hoy=sum(r['consulta']['inicio_hoy'] for r in rows), plazos_hoy=sum(r['consulta']['plazo_hoy'] for r in rows))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archivo')
    p.add_argument('--now', required=True, help='Hora real ISO 8601 con offset')
    p.add_argument('--grupo', choices=(*GROUPS, 'todas'), default='todas')
    p.add_argument('--texto'); p.add_argument('--contenedor-id'); p.add_argument('--etiqueta'); p.add_argument('--id')
    p.add_argument('--inbox', action='store_true'); p.add_argument('--resumen', action='store_true')
    p.add_argument('--bandera', choices=('inicio_atrasado','plazo_vencido','inicio_hoy','plazo_hoy','inicio_futuro','plazo_futuro','recordatorio_hoy'))
    a = p.parse_args()
    try:
        metadata, rows = load_snapshot(a.archivo, iso(a.now))
        filtered = [r for r in rows if (a.grupo == 'todas' or r['consulta']['grupo'] == a.grupo)
                    and (not a.bandera or r['consulta'][a.bandera])
                    and (not a.texto or a.texto.casefold() in r['titulo'].casefold())
                    and (not a.contenedor_id or r['id_contenedor'] == a.contenedor_id)
                    and (not a.etiqueta or a.etiqueta.casefold() in {v.strip().casefold() for v in r['etiquetas'].splitlines()})
                    and (not a.id or r['id'] == a.id) and (not a.inbox or r['es_entrada'] == 'Sí')]
        out = {**metadata, 'recuento_global': counts(rows), 'recuento_filtrado': counts(filtered)}
        if not a.resumen:
            out['tareas'] = filtered
        print(json.dumps(out, ensure_ascii=False, indent=2))
    except (ValueError, OSError) as exc:
        print('Exportación no validada: ' + str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
