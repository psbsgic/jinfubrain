from jinfubrain.data import Table
from jinfubrain.modelling.constant import ConstantLearner
from jinfubrain.widgets.utils.owlearnerwidget import OWBaseLearner
from jinfubrain.widgets.utils.widgetpreview import WidgetPreview


class OWConstant(OWBaseLearner):
    name = "Constant"
    description = "Predict the most frequent class or mean value " \
                  "from the training set."
    icon = "icons/Constant-symbolic.svg"
    replaces = [
        "jinfubrain.widgets.classify.owmajority.OWMajority",
        "jinfubrain.widgets.regression.owmean.OWMean",
    ]
    priority = 10
    keywords = "constant, majority, mean"

    LEARNER = ConstantLearner


if __name__ == "__main__":  # pragma: no cover
    WidgetPreview(OWConstant).run(Table("iris"))
