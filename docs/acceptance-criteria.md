# Required story issues (drafts)
Assign actual owners in GitHub; do not invent review history.

## Story 2 — Register a vehicle
- AC1: Valid plate, make, model and color appear in the driver's list.
- AC2: Plates outside 2–8 ASCII letters/digits are rejected (outer whitespace trimmed; uppercase stored).
- AC3: A duplicate plate is rejected, including across accounts; other drivers cannot see it.
- AC4: Anonymous registration redirects to login.
- AC5: Missing make, model or color is rejected.

## Story 3 — Apply for a permit
- AC1: A permit for an owned vehicle and existing zone appears as pending.
- AC2: Another driver's vehicle cannot be used or seen in the permit list.
- AC3: Unknown zones are rejected.
- AC4: Anonymous access redirects to login.

## Story 4 — Approve permits
- AC1: Admin sees pending applications.
- AC2: Approval appears in the driver's permit list.
- AC3: Rejection appears in the driver's permit list.
- AC4: Driver cannot view approval page or change a pending application.
- AC5: A final decision cannot be reversed through the pending decision endpoint.

## Story 6 — Manage lots
- AC1: Admin creates a lot visible on the public lot page.
- AC2: Admin edits a lot and the public list reflects the change.
- AC3: Zero, negative, fractional and nonnumeric capacities are rejected.
- AC4: Drivers cannot access management or create lots.
- AC5: Capacity cannot be reduced below existing occupancy.

Each criterion maps to the corresponding numbered test in tests/test_parking.py. Week 3 criteria are pending the instructor's actual change request.
