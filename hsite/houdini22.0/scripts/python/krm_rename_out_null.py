"""Rename the selected Null nodes to OUT_<current network name>.

Example: a Null inside /obj/building  ->  OUT_building

Usage (shelf tool / menu item):
    import krm_rename_out_null
    krm_rename_out_null.run()
"""

import hou

PREFIX = "OUT_"


def _selected_nulls():
    return [n for n in hou.selectedNodes() if n.type().name() == "null"]


def run():
    nulls = _selected_nulls()
    if not nulls:
        hou.ui.setStatusMessage("Null ノードを選択してください",
                                severity=hou.severityType.Warning)
        return

    renamed = []
    with hou.undos.group("Rename OUT Null"):
        for node in nulls:
            new_name = PREFIX + node.parent().name()
            if node.name() == new_name:
                continue
            # unique_name=True: if the name is taken, Houdini adds a number
            node.setName(new_name, unique_name=True)
            renamed.append(node.name())

    if renamed:
        hou.ui.setStatusMessage("Renamed: " + ", ".join(renamed))
