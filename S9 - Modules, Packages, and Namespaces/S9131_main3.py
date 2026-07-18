import sys
import S9131_importer

module1 = S9131_importer.import_('module1', 'S9131_mod1_source2.py', '.')

print('sys says: ', sys.modules.get('module1', 'module1 not found'))

import S9131_mod2
S9131_mod2.hello()