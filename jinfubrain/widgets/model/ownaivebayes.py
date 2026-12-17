"""Naive Bayes Learner
"""

from jinfubrain.data import Table
from jinfubrain.classification.naive_bayes import NaiveBayesLearner
from jinfubrain.widgets.utils.owlearnerwidget import OWBaseLearner
from jinfubrain.widgets.utils.widgetpreview import WidgetPreview


class OWNaiveBayes(OWBaseLearner):
    name = "Naive Bayes"
    description = "A fast and simple probabilistic classifier based on " \
                  "Bayes' theorem with the assumption of feature independence."
    icon = "icons/NaiveBayes-symbolic.svg"
    replaces = [
        "jinfubrain.widgets.classify.ownaivebayes.OWNaiveBayes",
    ]
    priority = 70
    keywords = "naive bayes"

    LEARNER = NaiveBayesLearner


if __name__ == "__main__":  # pragma: no cover
    WidgetPreview(OWNaiveBayes).run(Table("iris"))
