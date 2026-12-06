# Code structure reference

A quick guide to reading OBD-II style trouble codes. Exact definitions, especially for manufacturer-specific codes, must come from the manufacturer's service information or a scan tool that supports that make.

## The five characters

| Position | Example (P0171) | Meaning |
|----------|-----------------|---------|
| 1st | P | System: P powertrain, B body, C chassis, U network and communication |
| 2nd | 0 | 0 usually means a generic definition shared across makes. 1 usually means manufacturer specific. For 2 and 3 the split between generic and manufacturer specific depends on the system letter and range, so check before assuming |
| 3rd | 1 | Sub-system group. For generic powertrain codes this groups areas such as fuel and air metering, ignition and misfire, emissions controls, and transmission |
| 4th and 5th | 71 | The specific fault within that group |

Some manufacturers add extra characters or a failure type byte (for example a suffix that says "circuit short to ground" or "signal implausible"). Record it; it narrows the test plan.

## Code status

| Status | What it usually means | What to do |
|--------|-----------------------|------------|
| Pending | The fault was seen once but not confirmed on a following drive cycle | Record it; it may confirm, or may be an early warning |
| Confirmed or stored | The fault met the module's criteria to set and usually to turn on the warning light | Main lead for testing |
| Permanent | A confirmed emissions fault that cannot be cleared by a scan tool; it clears itself once the monitor runs and passes | Fix the fault and run the monitor; do not try to clear it |
| History or intermittent | The fault happened in the past and is not present now | Use freeze frame and counters to find the conditions |

Terms and exact behaviour vary by manufacturer and scan tool.

## Wording patterns in definitions

- **Circuit low or high:** the module saw a voltage outside its expected range. Think wiring, connector, reference, ground or component.
- **Circuit open or short:** an electrical fault in the circuit. Test the circuit before the component.
- **Range or performance:** the signal is within electrical limits but does not make sense against other readings. Often a genuine mechanical condition or a slow sensor.
- **System too lean or rich:** fuel correction reached its limit. The cause is usually outside the fuel trim system itself.
- **Lost communication:** a module stopped hearing another. Check power, ground and the network wiring for that module first.

## Record before clearing

- Every code from every module, with status and module name
- Freeze frame for each code
- Occurrence counters and timestamps, if the tool shows them
- Readiness monitor status
- Mileage at the time of reading
