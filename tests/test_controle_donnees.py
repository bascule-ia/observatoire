import pathlib, re, subprocess, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'echanges' / 'outils'))
import controle_donnees as c


class Controle(unittest.TestCase):
    def test_refuse(self):
        # Valeurs inventées, coupées pour que ce fichier ne se refuse pas lui-même.
        for texte in ('jean.dupont' + '@orange.fr', '06 12 34' + ' 56 78', 'FR14 2004 1010 ' + '0505 0001 3M02 606',
                      'C:\\' + 'Users\\x', 'ghp_' + 'a' * 36, 'https://drive.google' + '.com/file/d/x'):
            self.assertTrue(c.chercher(texte, []), texte)

    def test_accepte(self):
        for texte in ('contact@bascule-ia.org', 'presse@justice.gouv.fr', '325150.0792678962', 'SIREN 953001062'):
            self.assertEqual(c.chercher(texte, []), [], texte)

    def test_liste_privee_sans_afficher_la_valeur(self):
        self.assertEqual(c.chercher('chez Societe Fictive', [re.compile('societe fictive', re.I)]),
                         ['repère privé (client ou proche)'])

    def test_seul_le_neuf_compte(self):
        avant = ('a ' + 'x.y' + '@orange.fr').encode()
        self.assertEqual(c.examiner('f.md', avant + b' suite', [], {1}, deja=c.valeurs(avant, [])), [])

    def test_retire_mais_reste_dans_l_historique(self):
        script = str(pathlib.Path(c.__file__).resolve())
        with tempfile.TemporaryDirectory() as d:
            def git(*a):
                subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@example.com', *a], cwd=d, check=True, capture_output=True)

            def commit(texte):
                pathlib.Path(d, 'f.md').write_text(texte, encoding='utf-8')
                git('add', '-A')
                git('commit', '-qm', 'x')

            git('init', '-q')
            commit('vide')
            git('tag', 'base')
            commit('jean.dupont' + '@orange.fr')
            commit('retiré')
            r = subprocess.run([sys.executable, '-B', script, 'base', 'HEAD'], cwd=d, capture_output=True, text=True, encoding='utf-8')
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn('historique', r.stdout)


if __name__ == '__main__':
    unittest.main()
