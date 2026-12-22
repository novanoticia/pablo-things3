"""Comprueba la coherencia del repositorio: versiones, textos por idioma y enlaces."""
import hashlib
import json
import re
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILL = RAIZ / 'skills/things3/SKILL.md'
I18N = RAIZ / 'skills/things3/references/i18n'
IDIOMAS = ('en', 'fr')
INTACTOS = ('`SKILL.md`', '`atrasadas`', '`--grupo atrasadas`', '`Things 3 | Programadas`',
            '`Programadas de Things`', '`consultar_exportacion.py`')


def leer(ruta):
    return ruta.read_text(encoding='utf-8')


def filas(idioma):
    """Devuelve {ID: (texto en español, traducción)} de la tabla de un idioma."""
    texto = leer(I18N / f'{idioma}.md')
    return {m[1]: (m[2], m[3]) for m in re.finditer(r'^\| `(\w+)` \| (.+?) \| (.+?) \|$', texto, re.M)}


class TestVersiones(unittest.TestCase):
    def test_los_tres_manifiestos_coinciden(self):
        raiz = json.loads(leer(RAIZ / 'plugin.json'))
        claude = json.loads(leer(RAIZ / '.claude-plugin/plugin.json'))
        mercado = json.loads(leer(RAIZ / '.claude-plugin/marketplace.json'))['plugins'][0]
        self.assertEqual({raiz['version'], claude['version'], mercado['version']}, {raiz['version']})
        self.assertIn(f"## {raiz['version']} ", leer(RAIZ / 'CHANGELOG.md'))


class TestIdiomas(unittest.TestCase):
    def test_hay_un_fichero_por_idioma_declarado(self):
        self.assertEqual({p.stem for p in I18N.glob('*.md')}, set(IDIOMAS))
        bloque = leer(SKILL).split('<!-- i18n:inicio -->')[1].split('<!-- i18n:fin -->')[0]
        for idioma in IDIOMAS:
            self.assertIn(f'`{idioma}`', bloque)
            self.assertIn(f'`idioma={idioma}`', leer(RAIZ / 'README.md'))

    def test_las_traducciones_estan_al_dia(self):
        huella = hashlib.sha256(SKILL.read_bytes()).hexdigest()[:12]
        for idioma in IDIOMAS:
            with self.subTest(idioma):
                self.assertIn(f'idioma={idioma} fuente=SKILL.md fuente-sha256={huella} ',
                              leer(I18N / f'{idioma}.md').splitlines()[0],
                              f'revisa la traducción y pon fuente-sha256={huella}')

    def test_mismos_textos_y_originales_literales(self):
        original = leer(SKILL)
        referencia = {k: v[0] for k, v in filas(IDIOMAS[0]).items()}
        self.assertEqual(len(referencia), 12)
        for idioma in IDIOMAS:
            tabla = filas(idioma)
            self.assertEqual({k: v[0] for k, v in tabla.items()}, referencia)
            for clave, (es, traducido) in tabla.items():
                with self.subTest(idioma=idioma, clave=clave):
                    self.assertIn(es, original)
                    self.assertNotEqual(es, traducido)

    def test_los_contratos_de_maquina_no_se_traducen(self):
        for idioma in IDIOMAS:
            for literal in INTACTOS:
                with self.subTest(idioma=idioma, literal=literal):
                    self.assertIn(literal, leer(I18N / f'{idioma}.md'))

    def test_bloques_de_idioma_cerrados(self):
        for ruta in (SKILL, RAIZ / 'commands/things3.md'):
            marcas = re.findall(r'^<!-- i18n:(inicio|fin) -->$', leer(ruta), re.M)
            self.assertTrue(marcas)
            self.assertEqual(marcas, ['inicio', 'fin'] * (len(marcas) // 2))


class TestAppleScript(unittest.TestCase):
    def test_las_listas_internas_se_piden_por_id(self):
        # list "Today" falla si Things no está en inglés.
        self.assertNotRegex(leer(SKILL), r'\blist "')

    def test_las_fechas_no_dependen_de_la_region(self):
        for bloque in re.findall(r'```applescript\n(.*?)```', leer(SKILL), re.S):
            self.assertNotRegex(bloque, r'\bdate "')

    def test_la_fecha_de_inicio_usa_schedule(self):
        # activation date es de solo lectura en Things.
        bloques = ''.join(re.findall(r'```applescript\n(.*?)```', leer(SKILL), re.S))
        self.assertNotIn('activation date', bloques)
        self.assertIn('schedule newTask for fechaInicio', bloques)


class TestEnlaces(unittest.TestCase):
    def test_los_enlaces_relativos_existen(self):
        for ruta in RAIZ.rglob('*.md'):
            for destino in re.findall(r'\]\((?!https?:|#)([^)#?\s]+)', leer(ruta)):
                with self.subTest(fichero=ruta.name, destino=destino):
                    self.assertTrue((ruta.parent / destino.replace('%20', ' ')).exists())


if __name__ == '__main__':
    unittest.main()
