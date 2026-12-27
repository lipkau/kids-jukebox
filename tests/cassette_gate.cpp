#include "../cassette_gate.h"
#include <cassert>

int main() {
  CassetteGate gate;
  gate.seat(true);
  gate.scan(true, 10);
  gate.scan(true, 260);
  assert(!gate.ready());  // No UID at boot.
  gate.seat(false);
  gate.tag("nearby");
  gate.scan(true, 510);
  gate.scan(true, 760);
  assert(gate.uid().empty());

  gate.seat(true);
  gate.scan(true, 1010);
  assert(!gate.ready());
  gate.scan(false, 1260);
  gate.scan(true, 1510);
  assert(!gate.ready());
  gate.scan(true, 1760);
  assert(gate.uid() == "nearby");
  gate.scan(false, 2010);
  gate.expire(2509);
  assert(gate.ready());
  gate.expire(2510);
  assert(!gate.ready());
  gate.scan(true, 2760);
  gate.scan(true, 3010);
  assert(gate.ready());

  gate.seat(false);  // Opening one contact overrides NFC grace immediately.
  assert(gate.uid().empty());
  gate.seat(true);
  assert(!gate.ready());
  gate.scan(true, 3260);
  gate.scan(true, 3510);
  assert(gate.ready());
  gate.tag("other");
  gate.scan(true, 3760);
  gate.scan(true, 4010);
  assert(!gate.ready());  // A second tag cannot silently replace a seated title.
  gate.seat(false);
  gate.seat(true);
  gate.scan(true, 4260);
  gate.scan(true, 4510);
  assert(gate.uid() == "other");

  CassetteGate rollover;
  rollover.tag("one");
  rollover.seat(true);
  rollover.scan(true, UINT32_MAX - 300);
  rollover.scan(true, UINT32_MAX - 50);
  rollover.expire(698);
  assert(rollover.ready());
  rollover.expire(699);
  assert(!rollover.ready());
}
