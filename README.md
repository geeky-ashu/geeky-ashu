<img align="left" src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=12&duration=2000&pause=500&color=39D353&background=0D1117FF&multiline=true&repeat=true&width=380&height=240&lines=%24+.%2Fashutosh+--init;%5B%23%23%23%23......%5D+40%25++booting...;%5B%23%23%23%23%23%23%23%23..%5D+80%25++booting...;%5B%23%23%23%23%23%23%23%23%23%23%5D+100%25+ready;%3E+bootloader+%3A+u-boot+custom++%5BOK%5D;%3E+kernel+++++%3A+linux+5.x++++++%5BOK%5D;%3E+drv-core+++%3A+subsys+init++++%5BOK%5D;%3E+drivers++++%3A+spi+i2c+uart+++%5BOK%5D;%3E+yocto%2Fbsp++%3A+rootfs+ready+++%5BOK%5D;%24+%E2%96%88" width="380" alt="ashutosh-init"/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/identity-dark.svg">
  <img src="assets/profile/identity-light.svg" width="410" alt="Ashutosh Desai. Firmware and systems engineer. Close to hardware. Contributing upstream. 7+ years shipping production firmware. Arm, Linux, RTOS and platform security.">
</picture>

<br clear="all">

**I write code that runs before the OS wakes up.**

I build production firmware, bring up hardware, and debug the boundaries between devices, firmware and operating systems. My personal open-source work focuses on **memory safety, kernel correctness and trusted firmware**.

<p align="center">
<strong>15 merged fixes &nbsp; · &nbsp; 4 upstream projects &nbsp; · &nbsp; 1 CVE reporter credit</strong>
</p>

## Upstream Engineering

Selected work improving correctness and robustness in established systems projects:

<p>
<a href="https://github.com/torvalds/linux/commit/55bd5e685bda455b9b50c835f8c8442d52a344a3"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/linux-dark.svg">
  <img src="assets/profile/linux-light.svg" width="410" alt="Linux kernel: 8 merged commits. Memory safety and kernel correctness across KVM/AMD SEV, DRM/DisplayPort, V3D, NFC and Rust synchronization.">
</picture></a>
<a href="https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/49795"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/tfa-dark.svg">
  <img src="assets/profile/tfa-light.svg" width="410" alt="Arm Trusted Firmware: 3 merged fixes. IPI bounds, caller security flags, RMM initialization and LFA error handling.">
</picture></a>
</p>
<p>
<a href="https://github.com/OP-TEE/optee_os/pull/7774"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/optee-dark.svg">
  <img src="assets/profile/optee-light.svg" width="410" alt="OP-TEE: 3 merged fixes. Trusted-application buffer validation, pseudo-TA parameter handling and device-tree bounds.">
</picture></a>
<a href="https://github.com/zephyrproject-rtos/zephyr/pull/108357"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/zephyr-dark.svg">
  <img src="assets/profile/zephyr-light.svg" width="410" alt="Zephyr RTOS: 1 merged POSIX absolute-timer reference-time fix, plus separately credited CVE research.">
</picture></a>
</p>

<details>
<summary><strong>Explore all 15 merged fixes and additional contributions</strong></summary>

### Linux kernel

- [KVM/AMD SEV: fix page overflow in the debug encryption path](https://github.com/torvalds/linux/commit/78ee2d50185a037b3d2452a97f3dad69c3f7f389).
- [DisplayPort MST: fix buffer overflows during sideband chunk accumulation](https://github.com/torvalds/linux/commit/55bd5e685bda455b9b50c835f8c8442d52a344a3).
- [DisplayPort MST: validate two-byte fields in sideband replies](https://github.com/torvalds/linux/commit/6b89ba3dba2f583626fb693e47e951ffb8bf591f).
- [DisplayPort MST: fix out-of-bounds reads in DPCD/I2C replies](https://github.com/torvalds/linux/commit/1a8f537f5a1eeac941f262fe73078d6b08ba83c0).
- [V3D: prevent an infinite loop with an empty multisync extension](https://github.com/torvalds/linux/commit/fb44d589bf3148e13452185a6e772a7efbf2d684).
- [DRM/GEM: correct inconsistent framebuffer plane dimensions](https://github.com/torvalds/linux/commit/3d4c2268bd7243c3780fe32bf24ff876da272acf).
- [NFC: validate HCP header bounds](https://github.com/torvalds/linux/commit/f040e590c035bfd9553fe79ee9585caf1b14d67b).
- [Rust: add must-use annotations to synchronization guards and lock acquisition](https://github.com/torvalds/linux/commit/03e8578813157c74d9f7033bd797b3939f2facd6).

### Arm Trusted Firmware

- [Reject oversized IPI callback counts](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/49774).
- [Propagate the caller security flag to the EEMI PSCI handler](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/49795).
- [Correct RMM initialization return handling and LFA activation failure](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/49806).

**Additional credit, outside the 15 original fixes:**
- Merged backports of the security-flag fix to [LTS v2.12](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/53263) and [LTS v2.14](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/53241).
- [LFA component-ID validation](https://github.com/ARM-software/arm-trusted-firmware/commit/3675bd8931c5ac5ef3a598e3afa738e3107d66d6): signed-off contribution; patch authored by Manish V Badarkhe.

### OP-TEE

- [Correct the trusted-application tag buffer-size check](https://github.com/OP-TEE/optee_os/pull/7774).
- [Fix spurious errors in pseudo-TA parameter handling](https://github.com/OP-TEE/optee_os/pull/7784).
- [Correct device-tree provider-cell bounds checking](https://github.com/OP-TEE/optee_os/pull/7785).

### Zephyr RTOS

- [Correct the reference time used by POSIX absolute timers](https://github.com/zephyrproject-rtos/zephyr/pull/108357).

</details>

---

## Security Research

<p>
<a href="https://github.com/zephyrproject-rtos/zephyr/security/advisories/GHSA-9x5j-h3rh-x579"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile/security-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/profile/security-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/security-dark.svg">
  <img src="assets/profile/security-light.svg" width="840" alt="CVE-2026-10667. High-severity Zephyr kernel use-after-free. Credited reporter: geeky-ashu.">
</picture></a>
</p>

Discovered and reported a **high-severity kernel use-after-free** caused by inconsistent locking in Zephyr's SMP dynamic object list. Officially credited as the **reporter**, not the remediation author.

[Read the official advisory and reporter attribution](https://github.com/zephyrproject-rtos/zephyr/security/advisories/GHSA-9x5j-h3rh-x579)

### Technical Investigations

Public bug reports in the **Microsoft TPM reference implementation**, separate from merged fixes:
- [Authorization timeout: signed-integer overflow when negating INT32_MIN](https://github.com/microsoft/ms-tpm-20-ref/issues/124).
- [TPM unmarshalling: incorrect null-flag propagation](https://github.com/microsoft/ms-tpm-20-ref/issues/123).

Both reports are open as of December 20, 2026.

---

## Selected Projects

Hands-on explorations of boot, scheduling and hardware interfaces.

<p>
<a href="https://github.com/geeky-ashu/Custom_Bootloader"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/bootloader-dark.svg">
  <img src="assets/profile/bootloader-light.svg" width="410" alt="Custom Bootloader. Bare-metal bootloader for Arm Cortex-M.">
</picture></a>
<a href="https://github.com/geeky-ashu/Coperative-Scheduler"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/schedulers-dark.svg">
  <img src="assets/profile/schedulers-light.svg" width="410" alt="Task schedulers. Cooperative scheduling without an OS and timer-based periodic scheduling.">
</picture></a>
</p>
<p>
<a href="https://github.com/geeky-ashu/DMA-Programing"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/dma-dark.svg">
  <img src="assets/profile/dma-light.svg" width="410" alt="DMA Programming. DMA controller experiments in C.">
</picture></a>
<a href="https://github.com/geeky-ashu/Peeer-to-Peer-communication-using-RS-485-Link"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/rs485-dark.svg">
  <img src="assets/profile/rs485-light.svg" width="410" alt="RS-485 Peer-to-Peer. Peer-to-peer communication over RS-485.">
</picture></a>
</p>

**Scheduler implementations:** [Cooperative](https://github.com/geeky-ashu/Coperative-Scheduler) · [Periodic](https://github.com/geeky-ashu/Periodic-Scheduler)  
**Also exploring:** [Image Processing](https://github.com/geeky-ashu/Image_Processing) · Computer vision experiments

## Technical Focus

**Languages:** C · C++ · Python · Assembly  
**Systems:** Arm · Embedded Linux · RTOS · Device Drivers · Board Bring-Up  
**Trusted computing:** TF-A · OP-TEE · TPM · Platform Security  
**Tools:** GDB · Git · QEMU · Yocto

---

<div align="center">

<a href="https://www.linkedin.com/in/desaiashutosh"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>&nbsp;
<a href="mailto:ashutoshdesai993@gmail.com"><img src="https://img.shields.io/badge/Gmail-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"/></a>&nbsp;
<a href="https://github.com/geeky-ashu"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/></a>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:39D353,50:1a4d2e,100:0d1117&height=120&section=footer&animation=twinkling" width="100%"/>

</div>

