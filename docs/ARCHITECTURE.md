# Architecture

NEXUS CALC uses a modular architecture.

- core: expression evaluation and shared calculation rules
- engines: scientific operations
- solvers: symbolic mathematics
- matrix: linear algebra
- statistics: descriptive statistics
- graphing: mathematical visualization
- converters: unit conversion
- history: persistent calculation history
- ui: desktop application

The interface must call domain modules rather than implement
mathematical operations directly.

All new calculation features should include automated tests.
