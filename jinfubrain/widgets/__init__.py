"""

"""
import os
import sysconfig
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import jinfubrainwidget.workflow.discovery

# Entry point for main jinfubrain categories/widgets discovery
def widget_discovery(discovery):
    # type: (jinfubrainwidget.workflow.discovery.WidgetDiscovery) -> None
    from jinfubraincanvas.registry import CategoryDescription
    from jinfubraincanvas.registry.utils import category_from_package_globals
    from jinfubraincanvas.utils.pkgmeta import get_distribution


    dist = get_distribution("jinfu-brain")
    pkgs = [
        "jinfubrain.widgets.data",
        "jinfubrain.widgets.visualize",
        "jinfubrain.widgets.model",
        "jinfubrain.widgets.evaluate",
        "jinfubrain.widgets.unsupervised",
    ]
    for pkg in pkgs:
        discovery.handle_category(category_from_package_globals(pkg))
    # manually described category (without 'package' definition)
    discovery.handle_category(
        CategoryDescription(
            name="Transform",
            priority=1,
            background="#FF9D5E",
            icon="data/icons/Transform.svg",
            package=__package__,
        )
    )
    discovery.handle_category(
        CategoryDescription(
            name="jinfubrain Obsolete",
            package=__package__,
            hidden=True,
        )
    )
    for pkg in pkgs:
        discovery.process_category_package(pkg, distribution=dist)
    discovery.process_widget_module("jinfubrain.widgets.obsolete.owtable")


WIDGET_HELP_PATH = (
    ("{DEVELOP_ROOT}/doc/visual-programming/build/htmlhelp/index.html", None),
    (os.path.join(sysconfig.get_path("data"),
                  "share/help/en/jinfu-brain/htmlhelp/index.html"),
     None),
    ("https://docs.psbsgic.si/jinfubrain/3/visual-programming/", ""),
)
