# This file is part of Tryton.  The COPYRIGHT file at the top level of
# this repository contains the full copyright notices and license terms.

from trytond.modules.account_es.tests.tools import AccountEsTestMixin
from trytond.modules.company.tests import CompanyTestMixin
from trytond.tests.test_tryton import ModuleTestCase


class Aeat347TestCase(AccountEsTestMixin, CompanyTestMixin, ModuleTestCase):
    'Test Aeat347 module'
    module = 'aeat_347'
    extras = ['asset', 'asset_property', 'contract']

del ModuleTestCase
