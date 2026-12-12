import json
import tempfile
import unittest
from pathlib import Path
from consultar_exportacion import FIELDS, load_snapshot, iso, counts

NOW = iso('2026-12-12T20:43:00+01:00')
STAMP = '2026-12-11T21:00:22+01:00'


def row(ident='idA', start='', due='', **kwargs):
    r = dict.fromkeys(FIELDS, '')
    r.update(id=ident, titulo='Tarea de prueba', tipo='Tarea', estado='Abierta', fecha_inicio=start, plazo=due, es_entrada='No', en_registro='No', de_noche='No')
    r.update(kwargs)
    return r


class TestSnapshot(unittest.TestCase):
    def run_rows(self, rows, stamp=STAMP, total=None):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'test.json'
            path.write_text(json.dumps({'fecha_exportacion': stamp, 'total': len(rows) if total is None else total, 'tareas': rows}), encoding='utf-8')
            return load_snapshot(path, NOW)

    def test_groups_and_independent_flags(self):
        _, rows = self.run_rows([row('A','11 dic 2026, 0:00','13 dic 2026, 0:00'), row('B','12 dic 2026, 0:00'), row('C',due='1 ene 2027, 0:00'), row('D'), row('E',due='1 sept 2025, 0:00'), row('F','11 dic 2026, 0:00','12 dic 2026, 0:00')])
        self.assertEqual([counts(rows)[g] for g in ('atrasadas','hoy','futuras','sin_fecha')], [3,1,1,1])
        r = {x['id']: x['consulta'] for x in rows}
        self.assertTrue(r['A']['inicio_atrasado']); self.assertFalse(r['A']['plazo_vencido']); self.assertTrue(r['A']['plazo_futuro']); self.assertTrue(r['F']['plazo_hoy']); self.assertTrue(r['E']['plazo_vencido'])
        self.assertEqual(r['A']['enlace'], 'things:///show?id=A')

    def test_duplicate_same(self):
        m, rows = self.run_rows([row(), row()]); self.assertEqual(len(rows),1); self.assertEqual(m['duplicados_identicos'],1)

    def test_duplicate_conflict(self):
        with self.assertRaises(ValueError): self.run_rows([row(),row(titulo='distinto')])

    def test_same_title_distinct_ids(self):
        self.assertEqual(len(self.run_rows([row('A'),row('a')])[1]),2)

    def test_invalid_date(self):
        with self.assertRaises(ValueError): self.run_rows([row(start='31 feb 2026, 0:00')])

    def test_missing_id(self):
        with self.assertRaises(ValueError): self.run_rows([row('')])

    def test_wrong_total(self):
        with self.assertRaises(ValueError): self.run_rows([row()],total=2)

    def test_stale(self):
        self.assertTrue(self.run_rows([row()], stamp='2026-12-10T21:00:00+01:00')[0]['aviso_mas_24h'])
        self.assertFalse(self.run_rows([row()])[0]['aviso_mas_24h'])

    def test_future_stamp(self):
        with self.assertRaises(ValueError): self.run_rows([],stamp='2026-12-13T21:00:00+01:00')

    def test_missing_key(self):
        r=row(); del r['plazo']
        with self.assertRaises(ValueError): self.run_rows([r])

    def test_notes_preserved_and_reminder_only(self):
        _, rows = self.run_rows([row(notas='linea 1\nlinea 2',fecha_recordatorio='12 dic 2026, 21:30')]); self.assertEqual(rows[0]['notas'],'linea 1\nlinea 2'); self.assertEqual(rows[0]['consulta']['grupo'],'sin_fecha'); self.assertTrue(rows[0]['consulta']['recordatorio_hoy'])


if __name__ == '__main__':
    unittest.main()
