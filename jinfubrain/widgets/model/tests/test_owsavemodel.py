import unittest

from jinfubrain.classification.majority import MajorityLearner
from jinfubrain.data import Table
from jinfubrain.widgets.model.owsavemodel import OWSaveModel
from jinfubrain.widgets.utils.save.tests.test_owsavebase import \
    SaveWidgetsTestBaseMixin
from jinfubrain.widgets.tests.base import WidgetTest


class OWSaveTestBase(WidgetTest, SaveWidgetsTestBaseMixin):
    def setUp(self):
        self.widget = self.create_widget(OWSaveModel)
        self.model = MajorityLearner(Table("iris"))


if __name__ == "__main__":
    unittest.main()
