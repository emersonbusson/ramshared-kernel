# SPDX-License-Identifier: GPL-2.0-only
# Author: Emerson Busson
# Email: emersonbusson@gmail.com
# GitHub: https://github.com/emersonbusson
# LinkedIn: https://www.linkedin.com/in/emersonbusson
# Source: https://github.com/emersonbusson/ramshared-kernel
# File: Makefile

KDIR ?= /lib/modules/$(shell uname -r)/build
DRIVER := $(CURDIR)/drivers/block/ramshared

.PHONY: all check check-kdir clean
all: check-kdir
	$(MAKE) -C "$(KDIR)" M="$(DRIVER)" CONFIG_BLK_DEV_RAMSHARED=m modules

check:
	python3 -B tests/test_driver.py

check-kdir:
	@test -f "$(KDIR)/Makefile" && test -f "$(KDIR)/include/generated/autoconf.h" && test -s "$(KDIR)/Module.symvers" || { echo 'KDIR must point to a prepared kernel build with Module.symvers.' >&2; exit 1; }

clean: check-kdir
	$(MAKE) -C "$(KDIR)" M="$(DRIVER)" clean
