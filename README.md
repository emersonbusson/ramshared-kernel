# RamShared Kernel
<!--
Author: Emerson Busson
Email: emersonbusson@gmail.com
GitHub: https://github.com/emersonbusson
LinkedIn: https://www.linkedin.com/in/emersonbusson
Source: https://github.com/emersonbusson/ramshared-kernel
File: README.md
-->

This repository contains the experimental RamShared PCI block driver. It exposes
a dedicated, volatile memory aperture through the Linux block layer. Reads and
writes use CPU copies to memory-mapped I/O.

**Hardware requirement.** Use only a device with an independently verified
BAR0 storage contract. A PCI class, a large BAR or a GPU model cannot establish
that contract. Leave the module unloaded on display adapters. No graphics
adapter is qualified here for live swap.

## Build and check

Use a kernel build tree with matching generated headers and `Module.symvers`.
The source checks require Python 3 and run without hardware.

```sh
make check
mkdir -p "$HOME/.cache"
flock -x "$HOME/.cache/wsl-build.lock" make KDIR=/path/to/kernel/build
modinfo drivers/block/ramshared/ramshared.ko
```

On a shared WSL VM, run only one build at a time across projects.
Check active processes and containers first. Wait for any build that started
outside the lock. Use the same Linux account and lock file for every build,
including container builds launched in the foreground from the host.
Keep the lock file in place when the command finishes.

The build creates a module and leaves it unloaded. Compile results do not
establish hardware compatibility, reset recovery or throughput.

Read the [driver guide](Documentation/block/ramshared.rst) for its device
selection policy, limits and counters. See [LICENSE](LICENSE) for GPL v2.

## Releases

See the [changelog](CHANGELOG.md) and [release downloads](https://github.com/emersonbusson/ramshared-kernel/releases).
The release version comes from the module header. A release provides a source
archive and SHA-256 checksums. Download both assets into the same directory
and run `sha256sum -c SHA256SUMS.txt` before extracting the source.
Build the module against the kernel that will run it.
