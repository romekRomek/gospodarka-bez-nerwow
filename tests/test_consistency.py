"""Testy V1 (consistency.py, verify_claims.py) na złotym zbiorze z docs/verification.md."""
import json, pathlib, shutil, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import consistency, verify_claims  # noqa: E402

DATA = ROOT / 'src' / 'data'


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.data = self.tmp / 'data'
        shutil.copytree(DATA, self.data)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def edit(self, name, fn):
        f = self.data / f'{name}.json'
        o = json.loads(f.read_text(encoding='utf-8'))
        fn(o)
        f.write_text(json.dumps(o, ensure_ascii=False), encoding='utf-8')

    def msgs(self):
        return [f'{w}: {m}' for w, m in consistency.run(self.data)]


class Golden(Base):
    def test_pkb_39_vs_41_wykryte_w_prawdziwych_danych(self):
        hit = [m for m in self.msgs() if m.startswith('changelog.json') and '3,9%' in m and '4,1%' in m]
        self.assertTrue(hit, 'niespójność +3,9% (dziennik) vs 4,1% (węzeł) musi być wykryta')

    def test_niezgodny_sens_oczekiwal(self):
        self.edit('news', lambda n: n['shop']['pos'].insert(0, {'h': 'PKB rośnie', 'hk': 'Rynek oczekiwał +3,6% r/r'}))
        self.assertTrue(any('oczekiwał' in m and 'konsensusem' in m for m in self.msgs()))

    def test_atrybucja_z_cytatem_przechodzi(self):
        def fn(n):
            n['shop']['pos'].insert(0, {'h': 'x', 'hk': 'Analitycy spodziewali się 3,7%'})
        self.edit('news', fn)
        before = [m for m in self.msgs() if 'Analitycy' in m or 'analityc' in m.lower()]
        self.assertTrue(before)
        def add(c):
            c['claims'].append({'id': 'attr-1', 'kind': 'attribution', 'file': 'news', 'text': 'Analitycy spodziewali się 3,7%', 'quote': 'cytat ze źródła'})
        self.edit('claims', add)
        self.assertFalse([m for m in self.msgs() if 'Analitycy spodziewali' in m])

    def test_deficyt_73_vs_72(self):
        def fn(c):
            c['groups'].append({'id': 'def', 'label': 'Deficyt 2025', 'topic': 'deficyt', 'period': '2025', 'canonical': [7.3]})
        self.edit('claims', fn)
        self.edit('changelog', lambda c: c[0]['changes'].append({'id': 'debt', 't': 'Deficyt', 'from': '7,2% PKB (2025)', 'to': 'x', 'dir': 'flat', 'note': ''}))
        self.assertTrue(any('Deficyt 2025' in m and '7,2%' in m for m in self.msgs()))

    def test_wyliczenie_20_proc_przy_187(self):
        def fn(c):
            for x in c['claims']:
                if x['id'] == 'derrick-mc-3':
                    x['formula'] = {'a': 92.6, 'b': 114, 'tol': 0.5}   # −18,8%, a w tekście „ok. 20%”
        self.edit('claims', fn)
        self.assertTrue(any('wyliczenie a/b−1' in m for m in self.msgs()))

    def test_wyliczenie_czyste_dane_ok(self):
        self.assertFalse([m for m in self.msgs() if 'wyliczenie' in m])

    def test_brak_twierdzenia_dla_m(self):
        self.edit('claims', lambda c: c.update(claims=[x for x in c['claims'] if x['node'] != 'sun' or x['field'] != 'm']))
        self.assertTrue(any('steps.json:sun' in m and 'bez twierdzenia' in m for m in self.msgs()))

    def test_wartosc_poza_tekstem(self):
        def fn(c):
            c['claims'][0]['value'] = 77
        self.edit('claims', fn)
        self.assertTrue(any('nie występuje w tekście' in m for m in self.msgs()))

    def test_zrodlo_spoza_rejestru(self):
        self.edit('claims', lambda c: c['claims'][0].update(src=['nie-ma-takiego']))
        self.assertTrue(any('spoza rejestru' in m for m in self.msgs()))


class WValidate(Base):
    def test_znaleziska_jako_ostrzezenia_nie_bledy(self):
        import validate
        r = validate.run(self.data, ROOT / 'src' / 'template.html')
        self.assertFalse(r.errors)
        self.assertTrue(any('+3,9%' in w for w in r.warnings))


class Evaluate(unittest.TestCase):
    C = {'value': 6.1, 'anchor': 'wynagrodzenie'}

    def test_potwierdzone(self):
        r, frag = verify_claims.evaluate(self.C, 'Przeciętne wynagrodzenie wzrosło o 6,1% r/r.')
        self.assertEqual(r, 'potwierdzone')
        self.assertIn('6,1', frag)

    def test_rozbiezne_inna_liczba_przy_kotwicy(self):
        r, _ = verify_claims.evaluate(self.C, 'Przeciętne wynagrodzenie wzrosło o 5,9% r/r.')
        self.assertEqual(r, 'rozbieżne')

    def test_brak_w_tekscie(self):
        self.assertEqual(verify_claims.evaluate(self.C, 'Zupełnie inna strona')[0], 'brak w tekście')

    def test_liczba_to_nie_ten_sam_ciag(self):
        r, _ = verify_claims.evaluate({'value': 3.5, 'anchor': ''}, 'wzrost o 13,5% oraz 3,55')
        self.assertEqual(r, 'brak w tekście')

    def test_wskaznik_zamiast_procentu(self):
        # źródło podaje wskaźnik 110,1 (poprzedni okres = 100), a twierdzenie to +10,1%
        c = {'value': 10.1, 'anchor': 'Paliwa i smary', 'index': True}
        self.assertEqual(verify_claims.evaluate(c, 'Paliwa i smary do prywatnych środków transportu 110,1 92,4')[0], 'potwierdzone')
        self.assertEqual(verify_claims.evaluate(dict(c, value=9.1), 'Paliwa i smary do prywatnych środków transportu 110,1 92,4')[0], 'rozbieżne')

    def test_duza_liczba_ze_spacja(self):
        self.assertEqual(verify_claims.evaluate({'value': 4171, 'anchor': 'WIG20'}, 'WIG20 zamknął się na 4 171 pkt')[0], 'potwierdzone')

    def test_niedostepne_nie_jest_werdyktem(self):
        rows = verify_claims.verify(DATA, fetcher=lambda u: (403, None, 'HTTP 403'))
        import json
        snap = {c['id'] for c in json.loads((DATA / 'claims.json').read_text(encoding='utf-8'))['claims'] if c.get('snapshot')}
        live = [r for r in rows if r['id'] not in snap]
        self.assertTrue(live and all(r['result'] == 'niedostępne' for r in live))
        self.assertTrue(any(e.get('detail') == 'HTTP 403' for r in rows for e in r['evidence']))

    def test_potwierdzone_przez_podstawiony_fetch(self):
        page = '<html><body><script>x=1</script><p>Inflacja CPI w listopadzie wyniosła 3,1% r/r. Październik 3,5%.</p></body></html>'
        rows = verify_claims.verify(DATA, fetcher=lambda u: (200, page, None), only='shop')
        res = {r['id']: r['result'] for r in rows}
        self.assertEqual(res['shop-m-1'], 'potwierdzone')
        ev = rows[0]['evidence'][0]
        self.assertTrue(ev['sha256'] and ev['url'].startswith('http') and ev['fragment'])


class VerifyClaimsRoundingTest(unittest.TestCase):
    def test_value_matches_rounded_number_next_to_anchor(self):
        r, _ = verify_claims.evaluate({'value': 4171, 'anchor': '4170,92'}, 'WIG20 na zamknięciu wyniósł 4170,92 pkt (3,85%)')
        self.assertEqual(r, 'potwierdzone')

    def test_rounding_respects_precision_of_claimed_value(self):
        r, _ = verify_claims.evaluate({'value': 114, 'anchor': 'Brent settled'}, 'Brent settled at US$113.88 a barrel')
        self.assertEqual(r, 'potwierdzone')
        r, _ = verify_claims.evaluate({'value': 90, 'anchor': 'Brent settled'}, 'Brent settled at US$113.88 a barrel')
        self.assertEqual(r, 'rozbieżne')

    def test_thousands_separator_is_normalized(self):
        r, _ = verify_claims.evaluate({'value': 4320, 'anchor': '4 320'}, 'rekord zamknięcia 4320 pkt z 13.11')
        self.assertEqual(r, 'potwierdzone')

    def test_absolute_tolerance_for_approximate_claims(self):
        text = 'Cena ropy Brent wzrosła 24 listopada 2026 r. do 90,99 USD za baryłkę'
        self.assertEqual(verify_claims.evaluate({'value': 90, 'anchor': 'Cena ropy Brent', 'tol': 1.5}, text)[0], 'potwierdzone')
        self.assertEqual(verify_claims.evaluate({'value': 90, 'anchor': 'Cena ropy Brent'}, text)[0], 'rozbieżne')

    def test_non_numeric_claim_uses_anchor_only(self):
        r, _ = verify_claims.evaluate({'value': 'nr 1', 'anchor': 'największym dostawcą'}, 'Chiny największym dostawcą towarów do Polski')
        self.assertEqual(r, 'potwierdzone')



class VerifyClaimsSnapshotTest(unittest.TestCase):
    """Twierdzenia o zmiennych źródłach sprawdzamy względem dowodu z archiwum, nie strony na żywo."""

    def _run(self, value):
        import json, pathlib, tempfile
        tmp = pathlib.Path(tempfile.mkdtemp())
        snap = tmp / 'dowod.json'
        snap.write_text(json.dumps({'url': 'https://example.org/x', 'fetched': '2026-11-26T10:00:00Z', 'sha256_page_text': 'abc',
                                    'fragment': 'Obecny 94.943 Dzienna Zmiana 0.33 0.35%'}), encoding='utf-8')
        claim = {'id': 'c1', 'node': 'n', 'field': 'm', 'value': value, 'unit': 'USD', 'period': '2026-11-26', 'src': ['s'],
                 'anchor': 'Obecny', 'kind': 'market', 'tol': 1.5, 'snapshot': str(snap)}
        (tmp / 'claims.json').write_text(json.dumps({'claims': [claim]}), encoding='utf-8')
        (tmp / 'sources.json').write_text(json.dumps({'sources': [{'id': 's', 'url': 'https://example.org/x'}]}), encoding='utf-8')

        def boom(url):
            raise AssertionError('nie wolno pobierać strony, gdy jest dowód z archiwum')
        return verify_claims.verify(tmp, fetcher=boom)

    def test_snapshot_confirms_without_fetching(self):
        rows = self._run(95)
        self.assertEqual(rows[0]['result'], 'potwierdzone')
        self.assertIn('archiwum', rows[0]['evidence'][0]['detail'])

    def test_snapshot_wrong_value_is_divergent(self):
        self.assertEqual(self._run(90)[0]['result'], 'rozbieżne')


if __name__ == '__main__':
    unittest.main()
