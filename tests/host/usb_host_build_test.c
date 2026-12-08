/* SPDX-License-Identifier: GPL-3.0-only */
/* usb.c with the USB MIDI host code (usb_host.c, handoff 1015 U2) must compile clean in every configuration (host on / off,
 * USB audio on / off): syntax and warnings only (the registers are the chip's), -fsyntax-only. Build: see tests/run_tests.sh. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#define RING_PUBLISH() __asm__ volatile("" ::: "memory")
#ifndef FELUCCA_UAC
#define FELUCCA_UAC 1
#endif
#define FELUCCA_OTA 1
static volatile uint32_t fm1_ms;
static void fm1_wdt_feed(void) {}
static void fm1_delay_ms(uint32_t ms) { (void)ms; }
static uint32_t ota_now_ms(void) { return fm1_ms; }
static void ota_idle(void) {}
#include "usb.c"
int main(void) { return 0; }
