# SPDX-License-Identifier: GPL-2.0-only
# Author: Emerson Busson
# Email: emersonbusson@gmail.com
# GitHub: https://github.com/emersonbusson
# LinkedIn: https://www.linkedin.com/in/emersonbusson
# Source: https://github.com/emersonbusson/ramshared-kernel
# File: tests/test_driver.py

"""Source contract checks. No hardware or module loading required."""
from pathlib import Path
import unittest

DRIVER = Path(__file__).resolve().parents[1] / "drivers/block/ramshared"


class DriverContracts(unittest.TestCase):
    def test_device_selection_precedes_pci_access(self):
        source = (DRIVER / "main.c").read_text()
        before_enable = source[:source.index("pci_enable_device_mem(")]
        for guard in ("!storage_aperture || !storage_aperture[0]",
                      "strcmp(pci_name(pdev), storage_aperture) != 0"):
            refusal = before_enable.split(guard, 1)[1].split("}", 1)[0]
            self.assertIn("return -ENODEV;", refusal)

    def test_capacity_is_checked_at_mapping_time(self):
        source = (DRIVER / "dma.c").read_text().split("devm_ioremap_wc(", 1)[0]
        for limit in ("bar_len < rs_dev->capacity_bytes",
                      "rs_dev->capacity_bytes > SIZE_MAX", "IS_ALIGNED"):
            self.assertIn(limit, source)

    def test_io_bounds_and_reset_gate(self):
        source = (DRIVER / "queue.c").read_text()
        self.assertIn("check_shl_overflow(", source)
        self.assertIn("rs_dev->dma.size - pos", source)
        self.assertIn("BLK_STS_IOERR", source)
        before_io = source.split("static blk_status_t ramshared_queue_rq", 1)[1]
        self.assertLess(before_io.index("state != RAMSHARED_DEV_LIVE"),
                        before_io.index("blk_mq_start_request("))
        self.assertIn("memcpy_fromio(", source)
        self.assertIn("memcpy_toio(", source)

    def test_parameter_mutation_is_unsupported(self):
        source = (DRIVER / "control.c").read_text()
        case = source.split("case RAMSHARED_IOC_SET_PARAM:", 1)[1].split("default:", 1)[0]
        self.assertIn("return -EOPNOTSUPP;", case)


if __name__ == "__main__":
    unittest.main()
