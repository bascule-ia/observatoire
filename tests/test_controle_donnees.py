import pathlib, re, sys, unittest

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


if __name__ == '__main__':
    unittest.main()
