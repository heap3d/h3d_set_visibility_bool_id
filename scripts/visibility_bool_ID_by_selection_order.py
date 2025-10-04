#!/usr/bin/python
# ================================
# (C)2025 Dmytro Holub
# heap3d@gmail.com
# --------------------------------
# modo python
# Assign ID to selected 'visibility +bool by ID' nodes by selection order
# ================================

import modo


def main():
    items = modo.Scene().selected

    for i, item in enumerate(items, start=1):
        channel = item.channel('ValueB')
        if not channel:
            continue

        channel.set(i)


if __name__ == '__main__':
    main()
