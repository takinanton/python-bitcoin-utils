# Copyright (C) 2018-2025 The python-bitcoin-utils developers
#
# This file is part of python-bitcoin-utils
#
# It is subject to the license terms in the LICENSE file found in the top-level
# directory of this distribution.
#
# No part of python-bitcoin-utils, including this file, may be copied,
# modified, propagated, or distributed except according to the terms contained
# in the LICENSE file.


import contextlib
import io
import os
import re
import runpy
import unittest

from bitcoinutils.setup import setup
from bitcoinutils.transactions import Transaction
from bitcoinutils.utils import to_satoshis

EXAMPLE = os.path.join(
    os.path.dirname(__file__), "..", "examples", "spend_p2sh_transaction.py"
)


class TestSpendP2shExample(unittest.TestCase):
    def tearDown(self):
        setup("testnet")

    def test_leaves_a_fee(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            runpy.run_path(EXAMPLE, run_name="__main__")
        raw_tx = re.search(r"Raw signed transaction:\n(\w+)", output.getvalue())
        tx = Transaction.from_raw(raw_tx.group(1))

        # value of output 0 of 7db363d5...0c945b on testnet3
        spent_amount = 9000000
        fee = spent_amount - sum(txout.amount for txout in tx.outputs)
        self.assertEqual(fee, to_satoshis(0.01))


if __name__ == "__main__":
    unittest.main()
