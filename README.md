<p>
<picture>
  <source media="(max-width: 1100px) and (prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/profile/bring-up-mobile-still.png">
  <source media="(max-width: 1100px) and (prefers-reduced-motion: reduce)" srcset="assets/profile/bring-up-mobile-light-still.png">
  <source media="(max-width: 1100px) and (prefers-color-scheme: dark)" srcset="assets/profile/bring-up-mobile.gif">
  <source media="(max-width: 1100px)" srcset="assets/profile/bring-up-mobile-light.gif">
  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/profile/bring-up-still.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/profile/bring-up-light-still.png">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/bring-up.gif">
  <img src="assets/profile/bring-up-light.gif" width="100%" alt="Ashutosh Desai, Firmware &amp; Systems Engineer · 7+ years. C is the language, Arm is the architecture, and GDB is the therapist. Serial boot lights up the memory traces, security shield and four processor cores. I bring hardware to life. From first silicon to systems at scale.">
</picture>
</p>

<p>
<picture>
  <source media="(max-width: 1100px) and (prefers-color-scheme: dark)" srcset="assets/profile/record-mobile-dark.svg">
  <source media="(max-width: 1100px)" srcset="assets/profile/record-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/record-dark.svg">
  <img src="assets/profile/record-light.svg" width="100%" alt="19 merged changes · 5 projects · 1 CVE reporter credit">
</picture>
</p>

## `01 /` Upstream Engineering

Selected work improving correctness and robustness in established systems projects:

<p>
<picture>
  <source media="(max-width: 1100px) and (prefers-color-scheme: dark)" srcset="assets/profile/upstream-mobile-dark.svg">
  <source media="(max-width: 1100px)" srcset="assets/profile/upstream-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/upstream-dark.svg">
  <img src="assets/profile/upstream-light.svg" width="100%" alt="Upstream engineering: Linux kernel, 8 merged commits; Arm Trusted Firmware, 3 merged fixes; OP-TEE, 3 merged fixes; Zephyr RTOS, 4 merged commits.">
</picture>
</p>

**Linux AX.25: 1 merged commit** in [linux-netdev/mod-orphan](https://github.com/linux-netdev/mod-orphan/commit/e653f27001ca2a31a445ee20d9f90be65b85d7e3), separate from Linux mainline.

**Selected fixes:** [Linux](https://github.com/torvalds/linux/commit/55bd5e685bda455b9b50c835f8c8442d52a344a3) · [TF-A](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/49795) · [OP-TEE](https://github.com/OP-TEE/optee_os/pull/7774) · [Zephyr](https://github.com/zephyrproject-rtos/zephyr/pull/108357)

<details>
<summary><strong>Explore 19 merged changes and additional contributions</strong></summary>

### Linux kernel

- [KVM/AMD SEV: fix page overflow in the debug encryption path](https://github.com/torvalds/linux/commit/78ee2d50185a037b3d2452a97f3dad69c3f7f389).
- [DisplayPort MST: fix buffer overflows during sideband chunk accumulation](https://github.com/torvalds/linux/commit/55bd5e685bda455b9b50c835f8c8442d52a344a3).
- [DisplayPort MST: validate two-byte fields in sideband replies](https://github.com/torvalds/linux/commit/6b89ba3dba2f583626fb693e47e951ffb8bf591f).
- [DisplayPort MST: fix out-of-bounds reads in DPCD/I2C replies](https://github.com/torvalds/linux/commit/1a8f537f5a1eeac941f262fe73078d6b08ba83c0).
- [V3D: prevent an infinite loop with an empty multisync extension](https://github.com/torvalds/linux/commit/fb44d589bf3148e13452185a6e772a7efbf2d684).
- [DRM/GEM: correct inconsistent framebuffer plane dimensions](https://github.com/torvalds/linux/commit/3d4c2268bd7243c3780fe32bf24ff876da272acf).
- [NFC: validate HCP header bounds](https://github.com/torvalds/linux/commit/f040e590c035bfd9553fe79ee9585caf1b14d67b).
- [Rust: add must-use annotations to synchronization guards and lock acquisition](https://github.com/torvalds/linux/commit/03e8578813157c74d9f7033bd797b3939f2facd6).

### Linux AX.25

- [Check packet length after removing the AX.25 address header](https://github.com/linux-netdev/mod-orphan/commit/e653f27001ca2a31a445ee20d9f90be65b85d7e3).

### Arm Trusted Firmware

- [Reject oversized IPI callback counts](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/49774).
- [Propagate the caller security flag to the EEMI PSCI handler](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/49795).
- [Correct RMM initialization return handling and LFA activation failure](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/49806).

**Additional credit, excluded from the total:**
- Merged backports of the security-flag fix to [LTS v2.12](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/53263) and [LTS v2.14](https://review.trustedfirmware.org/c/TF-A/trusted-firmware-a/+/53241).
- [LFA component-ID validation](https://github.com/ARM-software/arm-trusted-firmware/commit/3675bd8931c5ac5ef3a598e3afa738e3107d66d6): signed-off contribution; patch authored by Manish V Badarkhe.

### OP-TEE

- [Correct the trusted-application tag buffer-size check](https://github.com/OP-TEE/optee_os/pull/7774).
- [Fix spurious errors in pseudo-TA parameter handling](https://github.com/OP-TEE/optee_os/pull/7784).
- [Correct device-tree provider-cell bounds checking](https://github.com/OP-TEE/optee_os/pull/7785).

### Zephyr RTOS

Merged together in [PR #108357](https://github.com/zephyrproject-rtos/zephyr/pull/108357):

- [Use the correct reference clock for absolute timers](https://github.com/zephyrproject-rtos/zephyr/commit/b980a2146c404902899d52608f0b1f993b71801f).
- [Make the relative timer duration conversion explicit](https://github.com/zephyrproject-rtos/zephyr/commit/cba1d1a836ac5a34a82394a0d6a633dac20153cd).
- [Test the reference clock used by absolute timers](https://github.com/zephyrproject-rtos/zephyr/commit/0d88638ded0881734d02bdd19afe0966ae3f0243).
- [Test for 32-bit truncation in absolute timers](https://github.com/zephyrproject-rtos/zephyr/commit/3dec3802fa1697707e60eec4d542874fc53b84ae).

</details>

---

## `02 /` Security Research

<p>
<a href="https://github.com/zephyrproject-rtos/zephyr/security/advisories/GHSA-9x5j-h3rh-x579"><picture>
  <source media="(max-width: 1100px) and (prefers-color-scheme: dark)" srcset="assets/profile/security-mobile-dark.svg">
  <source media="(max-width: 1100px)" srcset="assets/profile/security-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/security-dark.svg">
  <img src="assets/profile/security-light.svg" width="100%" alt="CVE-2026-10667. High-severity Zephyr kernel use-after-free. Credited reporter: geeky-ashu.">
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

## `03 /` Selected Projects

<p>
<a href="https://github.com/geeky-ashu/nanoRTOS"><picture>
  <source media="(max-width: 1100px) and (prefers-color-scheme: dark)" srcset="assets/profile/nanortos-mobile-dark.svg">
  <source media="(max-width: 1100px)" srcset="assets/profile/nanortos-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/nanortos-dark.svg">
  <img src="assets/profile/nanortos-light.svg" width="100%" alt="nanoRTOS: a real-time kernel built from scratch in C for Arm Cortex-M4F. Cooperative and preemptive scheduling, PendSV context switching, task CPU usage and deadlock detection via UART.">
</picture></a>
</p>

<p>
<picture>
  <source media="(max-width: 1100px) and (prefers-color-scheme: dark)" srcset="assets/profile/projects-mobile-dark.svg">
  <source media="(max-width: 1100px)" srcset="assets/profile/projects-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/projects-dark.svg">
  <img src="assets/profile/projects-light.svg" width="100%" alt="STM32 bootloader: UART commands, CRC checks, flash programming and application handoff. L1/L2 cache simulator: replay memory traces in C++ to study cache hits and misses.">
</picture>
</p>

**Source code:** [nanoRTOS](https://github.com/geeky-ashu/nanoRTOS) · [STM32 Bootloader](https://github.com/geeky-ashu/Custom_Bootloader) · [L1/L2 Cache Simulator](https://github.com/geeky-ashu/MultiLevel_Cache_Simulator)

## `04 /` Technical Focus

**Board bring-up** · Arm · Bare metal · Device drivers<br>
**Kernels & runtime** · Embedded Linux · RTOS · Scheduling<br>
**Platform security** · Trusted Firmware-A · OP-TEE · TPM<br>
**Languages** · C · C++ · Python · Assembly<br>
**Tools** · GDB · Git · QEMU · Yocto

`geeky-ashu ~ $ ./connect` &nbsp; [LinkedIn ↗](https://www.linkedin.com/in/desaiashutosh) · [Email ↗](mailto:ashutoshdesai993@gmail.com) · [GitHub ↗](https://github.com/geeky-ashu)

