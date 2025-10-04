#!/usr/bin/python
# ================================
# (C)2025 Dmytro Holub
# heap3d@gmail.com
# --------------------------------
# modo python
# Assign ID to selected 'visibility +bool by ID' nodes by selection order
# ================================

import modo

from h3d_utilites.scripts.h3d_utils import get_user_value


USERVALNAME_START = 'h3d_set_visibility_id_start'


def main():
    start = get_user_value(USERVALNAME_START)

    items = modo.Scene().selected

    for i, item in enumerate(items, start=start):
        channel = item.channel('ValueB')
        if not channel:
            continue

        channel.set(i)


if __name__ == '__main__':
    main()
