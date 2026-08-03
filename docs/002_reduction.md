# 002 - Reduction

## Problem

The current monolith state is heavy on conditional logic which makes debugging and tracking complicated. Furthermore, it makes unit tests a bear to properly accomplish. The goal now is to further reduce the amount of conditional logic in the base game and abstract out predicates or small helper functions to remove redundancies. This will help make things more individually testable.

### Starting stats

- 109 LOC
- Triple nested logic
- largest block has 8 conditional checks

### Ending stats

- 91 LOC
- Double nested logic
- largest block has 7 conditional checks